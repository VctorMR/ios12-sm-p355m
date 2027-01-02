#!/usr/bin/env python3
"""p355m.py : pone iOS 12.5.7 en una Samsung SM-P355M, o la pone al dia, desde Windows o Linux.

  comprobar    mira las herramientas, el paquete y la tablet. No escribe nada
  guardar      copia al PC las zonas "cache" y "system" de la tablet (carpeta copias/). Solo lee la tablet
  verificar    compara la tablet con el paquete. Solo lee
  instalar     escribe las dos zonas: menu y kernel ("cache") y la copia de iOS ("system")
  actualizar   escribe solo menu y kernel; iOS y tus datos no se tocan
  arrancar     arranca iOS desde la memoria interna
  paquete      (quien compila) hace el paquete: paquete CARPETA CACHE.ext2 IOS.img V8.img V1N.img VERSION

Opciones: --paquete CARPETA (por defecto ./paquete)   --fastboot PROGRAMA   --si (no pregunta)   --ensayo (todo menos escribir)

Solo usa la biblioteca normal de Python 3.8 o posterior. Solo escribe en "cache" y "system", las zonas del Android viejo, y solo con la orden
propia del cargador v8 (cz-write), que comprueba cada bloque. Nunca usa "fastboot flash", "erase" ni "reboot".
El iOS de la tablet (zona "userdata") no lo escribe este programa: se reinstala en la propia tablet, menu Recuperacion > Reinstalar iOS de cero.
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, time

BLOQUE = 4 << 20                                    # el cargador v8 escribe y suma de 4 en 4 MiB
ZONAS = {'cache': 50, 'system': 770}                # bloques de cada zona de esta placa
AQUI = os.path.dirname(os.path.abspath(__file__))


class Alto(Exception):
    pass


def exige(cierto, texto):
    if not cierto:
        raise Alto(texto)


def suma(datos):
    return hashlib.sha256(datos).hexdigest()[:32]


def suma_archivo(ruta):
    h = hashlib.sha256()
    with open(ruta, 'rb') as f:
        for b in iter(lambda: f.read(BLOQUE), b''):
            h.update(b)
    return h.hexdigest()


def limpia(t):
    """El numero de serie no sale nunca en pantalla."""
    return '\n'.join(x for x in t.splitlines() if 'serial' not in x.lower())


def busca_fastboot(dado):
    exe = 'fastboot.exe' if os.name == 'nt' else 'fastboot'
    for r in (dado, os.path.join(AQUI, 'platform-tools', exe), shutil.which('fastboot')):
        if r and os.path.isfile(r):
            return r
    return None


class Tablet:
    def __init__(self, fastboot):
        self.f = fastboot

    def orden(self, *a, t=90):
        exige(a[0] != 'oem' or len(' '.join(a)) <= 64, 'orden demasiado larga para el cargador')
        try:
            r = subprocess.run([self.f, *a], stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=t)
        except subprocess.TimeoutExpired:
            return 124, 'sin respuesta en %d s' % t
        return r.returncode, limpia(r.stdout.decode('utf-8', 'replace'))

    def cuantas(self):
        _, t = self.orden('devices', t=10)
        return sum(1 for x in t.splitlines() if re.search(r'\sfastboot\s*$', x))

    def espera(self, segundos):
        fin = time.time() + segundos
        while True:
            n = self.cuantas()
            exige(n < 2, 'hay varios aparatos en fastboot: deja solo la tablet')
            if n == 1:
                return True
            if time.time() > fin:
                return False
            time.sleep(1)

    def es_v8(self):
        rc, t = self.orden('oem', 'cz-hash', 'cache', '0', '1', t=20)
        return rc == 0 and bool(re.search(r'\b[0-9a-f]{32}\s*$', t, re.M))

    def sumas(self, zona, ks):
        r, i = {}, 0
        while i < len(ks):
            n = 1
            while i + n < len(ks) and ks[i + n] == ks[i] + n and n < 25:
                n += 1
            rc, t = self.orden('oem', 'cz-hash', zona, str(ks[i]), str(n))
            h = re.findall(r'\(bootloader\) ([0-9a-f]{32})\s*$', t, re.M)
            exige(rc == 0 and len(h) == n, 'no se pudo leer %s, bloque %d: %s' % (zona, ks[i], t[-150:]))
            r.update(zip(ks[i:i + n], h))
            i += n
        return r


class Paquete:
    def __init__(self, carpeta):
        self.dir = carpeta
        m = os.path.join(carpeta, 'manifiesto.json')
        exige(os.path.isfile(m), 'no hay paquete en %s (falta manifiesto.json)' % carpeta)
        with open(m, encoding='utf-8') as f:
            self.m = json.load(f)
        exige(self.m.get('formato') == 1 and self.m.get('modelo') == 'SM-P355M', 'el paquete no es para la SM-P355M')
        for n in ('cache', 'system', 'v8', 'v1n'):
            a = self.m['archivos'][n]
            exige(re.fullmatch(r'[A-Za-z0-9._-]+', a['nombre']), 'nombre raro en el manifiesto')
            exige(os.path.isfile(self.ruta(n)) and os.path.getsize(self.ruta(n)) == a['bytes'], 'falta o esta incompleto: ' + a['nombre'])

    def ruta(self, n):
        return os.path.join(self.dir, self.m['archivos'][n]['nombre'])

    def comprueba(self, nombres):
        for n in nombres:
            print('  sumando %s ...' % self.m['archivos'][n]['nombre'], flush=True)
            exige(suma_archivo(self.ruta(n)) == self.m['archivos'][n]['sha256'], 'archivo danado: ' + self.m['archivos'][n]['nombre'])

    def bloques(self, zona):
        with open(self.ruta(zona), 'rb') as f:
            return [suma(b) for b in iter(lambda: f.read(BLOQUE), b'')]


def medidas(zona, ruta):
    """La imagen de cache llena su zona; la copia de iOS empieza por P3RS0001 y puede acabar antes."""
    n = os.path.getsize(ruta)
    with open(ruta, 'rb') as f:
        cabeza = f.read(1082)
    exige(n % BLOQUE == 0, 'tamano raro: ' + ruta)
    if zona == 'cache':
        exige(n == ZONAS[zona] * BLOQUE and cabeza[1080:1082] == b'\x53\xef', 'no es una imagen de menu y kernel: ' + ruta)
    else:
        exige(2 * BLOQUE <= n <= ZONAS[zona] * BLOQUE and cabeza[:8] == b'P3RS0001', 'no es una copia de iOS: ' + ruta)


def pregunta(a, texto, palabra):
    if a.si:
        return
    print(texto)
    exige(input('Escribe %s para seguir: ' % palabra).strip() == palabra, 'cancelado, no se ha escrito nada')


def conecta(a):
    f = busca_fastboot(a.fastboot)
    exige(f, 'falta fastboot (platform-tools de Google): usa p355m.cmd o p355m.sh, que lo ponen')
    t = Tablet(f)
    if not t.espera(2):
        print('Pon la tablet en fastboot: menu de arranque > Fastboot, con el cable en el PC. Espero 3 minutos...', flush=True)
        exige(t.espera(180), 'la tablet no aparece en fastboot (en Windows mira "Driver" en LEEME.md)')
    return t


def entra_v8(t, p):
    if t.es_v8():
        return
    p.comprueba(['v8'])
    print('  cargando el escritor v8 en la RAM ...', flush=True)
    rc, x = t.orden('boot', p.ruta('v8'), t=60)
    exige(rc == 0, 'la tablet no acepta el cargador: ' + x[-150:])
    time.sleep(6)
    exige(t.espera(90), 'la tablet no ha vuelto despues de cargar v8')
    exige(t.es_v8(), 'lo que contesta no es el cargador v8 de la SM-P355M: no sigo')


def compara(t, p, zona):
    w = p.bloques(zona)
    g = t.sumas(zona, list(range(len(w))))
    mal = [k for k in range(len(w)) if g[k] != w[k]]
    print('  %s: %d de %d bloques distintos' % (zona, len(mal), len(w)), flush=True)
    return w, g, mal


def copias_de(zona):
    d = os.path.join(AQUI, 'copias')
    if not os.path.isdir(d):
        return []
    return [os.path.join(d, x) for x in sorted(os.listdir(d)) if x.startswith(zona + '-') and x.endswith('.img')]


def guarda(t, zona):
    n = ZONAS[zona]
    g = t.sumas(zona, list(range(n)))
    for r in copias_de(zona):
        if os.path.getsize(r) == n * BLOQUE:
            with open(r, 'rb') as f:
                if all(suma(f.read(BLOQUE)) == g[k] for k in range(n)):
                    print('  %s: ya hay una copia igual (%s)' % (zona, os.path.basename(r)))
                    return
    os.makedirs(os.path.join(AQUI, 'copias'), exist_ok=True)
    exige(shutil.disk_usage(AQUI).free > (n + 20) * BLOQUE, 'no cabe la copia de %s en este disco' % zona)
    fin = os.path.join(AQUI, 'copias', '%s-%s.img' % (zona, time.strftime('%Y%m%d-%H%M%S')))
    with tempfile.TemporaryDirectory() as d, open(fin + '.parcial', 'wb') as o:
        x = os.path.join(d, 'trozo')
        for k in range(0, n, 10):
            c = min(10, n - k)
            rc, m = t.orden('oem', 'read-partition', '%s:0x%x:0x%x' % (zona, k * BLOQUE, c * BLOQUE))
            exige(rc == 0, 'no se pudo leer: ' + m[-150:])
            rc, m = t.orden('get_staged', x)
            exige(rc == 0 and os.path.getsize(x) == c * BLOQUE, 'no llego entero: ' + m[-150:])
            with open(x, 'rb') as f:
                for j in range(c):
                    b = f.read(BLOQUE)
                    exige(suma(b) == g[k + j], 'la copia no coincide con la tablet, bloque %d' % (k + j))
                    o.write(b)
            print('\r  %s: %d %%' % (zona, 100 * (k + c) // n), end='', flush=True)
    os.replace(fin + '.parcial', fin)
    print('\n  %s: guardada y comparada' % zona)


def escribe(t, p, zona, ensayo):
    w, g, mal = compara(t, p, zona)
    if not mal:
        return
    if ensayo:
        print('  ensayo: se escribirian %d bloques, %d MB' % (len(mal), len(mal) * 4))
        return
    rc, x = t.orden('oem', 'cz-arm', zona.upper() + '-ONLY')
    exige(rc == 0, 'el cargador no deja escribir: ' + x[-150:])
    with open(p.ruta(zona), 'rb') as f, tempfile.TemporaryDirectory() as d:
        r = os.path.join(d, 'bloque')

        def pon(k, b):
            for _ in range(3):
                with open(r, 'wb') as o:
                    o.write(b)
                rc, x = t.orden('stage', r)
                if rc == 0:
                    rc, x = t.orden('oem', 'cz-write', zona, str(k), suma(b))
                if rc == 0:
                    return
                exige('refused' not in x and 'differs after' not in x and 'write)' not in x, 'bloque %d rechazado o chip con fallos: %s' % (k, x[-150:]))
                time.sleep(1)
            raise Alto('no se pudo escribir el bloque %d. Repite la orden: sigue donde se quedo' % k)

        def trozo(k):
            f.seek(k * BLOQUE)
            return f.read(BLOQUE)
        pon(0, bytes(BLOQUE))                       # sin cabecera valida mientras se copia: nada a medias puede arrancar
        resto = [k for k in mal if k]
        for i, k in enumerate(resto):
            pon(k, trozo(k))
            if i % 5 == 4 or i + 1 == len(resto):
                print('\r  %s: %d %%' % (zona, 100 * (i + 1) // len(resto)), end='', flush=True)
        if resto:
            print()
        g = t.sumas(zona, list(range(len(w))))
        peor = [k for k in range(1, len(w)) if g[k] != w[k]]
        exige(not peor, 'bloques distintos despues de escribir: %s' % peor[:10])
        pon(0, trozo(0))
    exige(t.sumas(zona, [0])[0] == w[0], 'el primer bloque no quedo bien: repite la orden')
    print('  %s: escrita, 0 bloques distintos' % zona)


def hace_paquete(x):
    exige(len(x) == 6, 'uso: paquete CARPETA CACHE.ext2 IOS.img V8.img V1N.img VERSION')
    d, c, s, v8, v1n, version = x
    medidas('cache', c)
    medidas('system', s)
    os.makedirs(d, exist_ok=True)
    exige(not os.listdir(d), 'la carpeta no esta vacia: ' + d)
    m = {'formato': 1, 'modelo': 'SM-P355M', 'version': version, 'hecho': time.strftime('%Y-%m-%d %H:%M'), 'archivos': {}}
    for n, origen, nombre in (('cache', c, 'menu-kernel.ext2'), ('system', s, 'ios-copia.img'), ('v8', v8, 'lk2nd-v8.img'), ('v1n', v1n, 'lk2nd-v1n.img')):
        r = os.path.join(d, nombre)
        shutil.copyfile(origen, r)
        h = suma_archivo(r)
        exige(h == suma_archivo(origen), 'mala copia: ' + nombre)
        m['archivos'][n] = {'nombre': nombre, 'bytes': os.path.getsize(r), 'sha256': h}
    with open(os.path.join(d, 'manifiesto.json'), 'w', encoding='utf-8') as f:
        json.dump(m, f, indent=1)
    print('Paquete %s listo en %s. Lleva iOS y la identidad de TU tablet: no lo publiques ni lo compartas.' % (version, d))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('orden', choices=('comprobar', 'guardar', 'verificar', 'instalar', 'actualizar', 'arrancar', 'paquete'))
    ap.add_argument('resto', nargs='*')
    ap.add_argument('--paquete', default=os.path.join(AQUI, 'paquete'))
    ap.add_argument('--fastboot')
    ap.add_argument('--si', action='store_true')
    ap.add_argument('--ensayo', action='store_true')
    a = ap.parse_args()
    if a.orden == 'paquete':
        return hace_paquete(a.resto)
    exige(not a.resto, 'sobra: ' + ' '.join(a.resto))
    if a.orden == 'guardar' or a.orden == 'arrancar' or a.orden == 'verificar' or a.orden == 'comprobar':
        p = Paquete(a.paquete)
    else:
        p = Paquete(a.paquete)
        medidas('cache', p.ruta('cache'))
        medidas('system', p.ruta('system'))
    print('Paquete: %s (%s)' % (p.m['version'], p.m['hecho']))
    zonas = ['cache'] if a.orden == 'actualizar' else ['cache', 'system']
    if a.orden == 'comprobar':
        p.comprueba(['cache', 'system', 'v8', 'v1n'])
        f = busca_fastboot(a.fastboot)
        print('fastboot: ' + (f or 'FALTA'))
        n = Tablet(f).cuantas() if f else 0
        print('tablet: ' + ('en fastboot' if n == 1 else 'no esta en fastboot' if n == 0 else 'hay varias'))
        return
    if a.orden in ('instalar', 'actualizar'):
        p.comprueba(zonas)
    t = conecta(a)
    if a.orden == 'arrancar':
        return arranca(t, p)
    entra_v8(t, p)
    if a.orden == 'guardar':
        for z in zonas:
            guarda(t, z)
        return
    if a.orden == 'verificar':
        mal = sum(len(compara(t, p, z)[2]) for z in zonas)
        print('IGUAL que el paquete' if not mal else 'DISTINTA del paquete')
        return 1 if mal else 0
    if not a.ensayo:
        for z in zonas:
            if not copias_de(z):
                print('Aun no hay copia de "%s": la guardo antes de escribir.' % z)
                guarda(t, z)
        pregunta(a, '\nVoy a escribir en la memoria interna de la tablet: %s.\nLo que Android tuviera ahi se pierde (queda en copias/). No quites el cable.' % ' y '.join(zonas), 'ESCRIBIR')
    for z in reversed(zonas):                       # el kernel al final: la tablet no intenta arrancar algo sin su copia
        escribe(t, p, z, a.ensayo)
    if a.ensayo:
        return
    arranca(t, p)
    if a.orden == 'instalar':
        print('\nSi es la primera vez: menu de arranque > Recuperacion > Reinstalar iOS de cero (lo confirmas tu en la tablet; BORRA Android y sus datos).')


def arranca(t, p):
    p.comprueba(['v1n'])
    rc, x = t.orden('boot', p.ruta('v1n'), t=60)
    exige(rc == 0, 'no acepta el cargador: ' + x[-150:])
    time.sleep(4)
    exige(t.espera(90), 'la tablet no ha vuelto')
    rc, x = t.orden('continue', t=25)
    exige(rc == 0, 'no arranca: ' + x[-150:])
    print('Arrancando desde la memoria interna. Si se queda en la pantalla de carga, pulsa el boton de encendido.')


if __name__ == '__main__':
    try:
        sys.exit(main() or 0)
    except Alto as e:
        sys.exit('ALTO: %s' % e)
    except KeyboardInterrupt:
        sys.exit('\nCancelado. Si estaba escribiendo, repite la misma orden: sigue donde se quedo.')
