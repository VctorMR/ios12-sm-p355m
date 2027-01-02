#!/bin/bash
# prueba.sh : p355m.py contra la tablet de mentira (Linux). Acaba en "TODO BIEN" o en el primer fallo
set -u; H=$(cd "$(dirname "$0")/.." && pwd); W=$(mktemp -d); trap 'rm -rf "$W"' EXIT; export FALSA=$W/tablet; mkdir -p $FALSA $W/h; sed "s/.system.: 770/'system': 60/" $H/p355m.py > $W/h/p355m.py; sed "s/.system.: 770/'system': 60/" $H/pruebas/fastboot_falso.py > $W/falso.py      # zona pequena: la prueba dura segundos
printf '#!/bin/bash\nexec python3 -I %s "$@"\n' $W/falso.py > $W/fastboot; chmod +x $W/fastboot; ok=0
si() { echo "ok: $1"; ok=$((ok+1)); }; mal() { echo "MAL: $1"; cat $W/out; exit 1; }
p() { python3 -I $W/h/p355m.py --fastboot $W/fastboot --si "$@" > $W/out 2>&1; }
python3 -I - $W <<'P'
import os, sys; W = sys.argv[1]; C = 4 << 20
def im(n, blocks, seed, head=b'', at=0):
    with open(n, 'wb') as f:
        for k in range(blocks): f.write(bytes([(seed * 31 + k * 7) % 251]) * 64 + bytes(C - 64))
        f.seek(at); f.write(head)
im(W + '/tablet/cache', 50, 1); im(W + '/tablet/system', 60, 2)
im(W + '/c.ext2', 50, 3, b'\x53\xef', 1080); im(W + '/s.img', 40, 4, b'P3RS0001'); open(W + '/v8', 'wb').write(b'V8' + bytes(100)); open(W + '/v1n', 'wb').write(b'V1N' + bytes(100))
P
p comprobar && mal "sin paquete tenia que parar"; si "sin paquete para"
p paquete $W/h/paquete $W/c.ext2 $W/s.img $W/v8 $W/v1n prueba-1 || mal paquete; si paquete
p paquete $W/h/p2 $W/s.img $W/s.img $W/v8 $W/v1n x && mal "imagen cambiada aceptada"; si "imagen equivocada rechazada"
p comprobar || mal comprobar; grep -q NUMERODESERIE $W/out && mal "sale el numero de serie"; si "comprobar, sin numero de serie"
p --ensayo instalar || mal ensayo; [ -e $FALSA/escritos ] && mal "el ensayo escribio"; si "ensayo no escribe"
p verificar && mal "verificar tenia que ver diferencias"; si "verificar ve diferencias"
cp $FALSA/cache $W/cache0; cp $FALSA/system $W/system0
FALLA=7 p actualizar || mal "actualizar"; cmp -s $FALSA/cache $W/c.ext2 || mal "cache distinta"; cmp -s $FALSA/system $W/system0 || mal "actualizar toco system"; [ "$(cat $FALSA/arrancada)" = V1N ] || mal arranque
cmp -s $W/h/copias/cache-*.img $W/cache0 || mal "copia previa"; si "actualizar: copia antes, un fallo de USB, solo cache, arranca"
[ "$(head -1 $FALSA/escritos)" = "cache 0" ] && [ "$(tail -1 $FALSA/escritos)" = "cache 0" ] || mal "orden del bloque 0"; si "bloque 0 primero vacio y al final"
echo V8 | tr -d '\n' > $FALSA/cargador; CORTA=20 p instalar; python3 -I -c "import sys; sys.exit(any(open('$FALSA/system','rb').read(64)))" || mal "a medias y con cabecera"; si "cortado a medias: sin cabecera valida"
p instalar || mal "seguir despues del corte"; cmp -s <(head -c $((40*4194304)) $FALSA/system) $W/s.img || mal "system distinta"; cmp -s <(tail -c +$((40*4194304+1)) $FALSA/system) <(tail -c +$((40*4194304+1)) $W/system0) || mal "escribio de mas"; si "instalar sigue donde se quedo y no toca el resto"
p verificar || mal "verificar al final"; si "verificar: igual"
printf X | dd of=$W/h/paquete/menu-kernel.ext2 bs=1 seek=5000000 conv=notrunc 2>/dev/null; p actualizar && mal "paquete danado aceptado"; si "paquete danado rechazado"
echo "TODO BIEN ($ok)"
