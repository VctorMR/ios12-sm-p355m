#!/usr/bin/env python3
"""Un fastboot de mentira con una "tablet" en la carpeta $FALSA: para probar p355m.py sin tablet. Falla a proposito en el bloque $FALLA una vez."""
import hashlib, os, sys
D = os.environ['FALSA']; C = 4 << 20; a = sys.argv[1:]; N = {'cache': 50, 'system': 770}
P = lambda n: os.path.join(D, n)
def ok(t=''): sys.stderr.write(t + 'OKAY [  0.001s]\nFinished. Total time: 0.001s\n'); sys.exit(0)
def no(t): sys.stderr.write("FAILED (remote: '%s')\n" % t); sys.exit(1)
def lee(n, d=''): return open(P(n)).read() if os.path.exists(P(n)) else d
def pon(n, t): open(P(n), 'w').write(t)
cual = lee('cargador', 'menu')
if a == ['devices']: print('NUMERODESERIE\tfastboot'); sys.exit(0)
if a[0] == 'boot': pon('cargador', open(a[1], 'rb').read(16).decode('latin1').strip('\0')); pon('armada', ''); ok('Sending\n')
if a[0] == 'continue': pon('arrancada', cual); ok()
if a[0] == 'stage': open(P('etapa'), 'wb').write(open(a[1], 'rb').read()); ok()
if a[0] == 'get_staged': open(a[1], 'wb').write(open(P('salida'), 'rb').read()); ok()
if a[0] != 'oem' or cual != 'V8': no('unknown command')
o = a[1:]
if o[0] == 'cz-hash':
    k, n = int(o[2]), int(o[3])
    if n > 25 or k + n > N[o[1]]: no('range refused')
    f = open(P(o[1]), 'rb'); f.seek(k * C)
    for _ in range(n): sys.stderr.write('(bootloader) %s\n' % hashlib.sha256(f.read(C)).hexdigest()[:32])
    ok()
if o[0] == 'cz-arm': pon('armada', o[1][:-5].lower()); ok()
if o[0] == 'cz-write':
    k = int(o[2]); b = open(P('etapa'), 'rb').read()
    if lee('armada') != o[1]: no('refused: not armed')
    if hashlib.sha256(b).hexdigest()[:32] != o[3] or len(b) != C: no('refused: hash')
    pon('escritos', lee('escritos') + '%s %d\n' % (o[1], k))
    if os.environ.get('FALLA') == str(k) and not os.path.exists(P('fallo')): pon('fallo', '1'); no('usb')
    if os.environ.get('CORTA') == str(k): os.kill(os.getppid(), 9); sys.exit(1)
    f = open(P(o[1]), 'r+b'); f.seek(k * C); f.write(b); f.close(); ok()
if o[0] == 'read-partition':
    z, q, n = o[1].split(':'); f = open(P(z), 'rb'); f.seek(int(q, 16)); open(P('salida'), 'wb').write(f.read(int(n, 16))); ok()
no('unknown command')
