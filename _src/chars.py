"""The soi's own cast, drawn in code: bold ink outline with a white sticker edge. Original drawings, one per page, decoration only."""
INK = '#10222e'
def _s(d, w=16): return f'<path d="{d}" fill="#fff" stroke="#fff" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"/>'
def _p(d, f='none', w=5.5, c=INK, x=''): return f'<path d="{d}" fill="{f}" stroke="{c}" stroke-width="{w}" stroke-linejoin="round" stroke-linecap="round"{x}/>'
def _f(d, f): return f'<path d="{d}" fill="{f}"/>'
def _c(x, y, r, f, ry=None, x2=''): return f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{ry or r}" fill="{f}"{x2}/>'
def _tube(d, f, w): return _p(d, w=w + 10) + _p(d, w=w, c=f)
def _g(cls, inner): return f'<g class="{cls}">{inner}</g>'
def _eye(x, y, r=8.5, look=(2, -3)): return f'<g class="ck-eye" style="transform-origin:{x}px {y}px">{_c(x, y, r, INK, r*1.15)}{_c(x+look[0], y+look[1], r*.36, "#fff")}</g>'
def _svg(k, box, inner): return f'<svg class="ck ck-{k}" viewBox="{box}" aria-hidden="true" focusable="false">{inner}</svg>'

def cat():
    """A ginger soi cat with a tipped ear, lying along the top of a sign. The ledge is at y=172."""
    tail = 'M204 150C238 150 250 176 238 212'; body = 'M52 172C48 120 92 88 148 88C206 88 230 130 222 172Z'
    head = 'M42 96C38 76 38 54 42 32C43 27 48 26 52 29L72 48C84 44 100 44 112 48L122 38C125 35 129 36 132 38L138 43C141 46 142 60 145 74C148 84 147 94 144 102C136 124 116 134 93 134C69 134 49 122 42 96Z'
    paws = 'M66 158C66 148 96 148 96 158V182C96 194 66 194 66 182Z', 'M106 158C106 148 136 148 136 158V182C136 194 106 194 106 182Z'
    G, D, W = '#e8913f', '#b95f1c', '#fff4e2'
    return _svg('cat', '24 16 244 216', _g('ck-tail', _p(tail, w=42, c='#fff')) + _s(body) + _s(head) + ''.join(map(_s, paws)) +
      _g('ck-tail', _tube(tail, G, 17) + _p('M233 172L247 168M238 190L250 190', w=6, c=D)) + _p(body, G) + _p('M160 92C160 102 158 110 154 116M182 98C184 108 182 118 177 125M202 112C205 122 204 131 199 138', w=7, c=D) +
      _p(paws[0], W) + _p(paws[1], W) + _p('M76 184V190M86 184V190M116 184V190M126 184V190', w=4) +
      _g('ck-head', _p(head, G) + _f('M50 42L64 55C58 59 54 64 51 70C49 60 49 50 50 42Z', '#f3b7a4') + _f('M128 47L134 52C136 58 137 64 138 70C134 64 130 60 124 57Z', '#f3b7a4') + _p('M93 50V64M81 52L83 63M105 52L103 63', w=6, c=D) +
         _f('M93 92C104 92 114 98 114 110C114 122 104 129 93 129C82 129 72 122 72 110C72 98 82 92 93 92Z', W) + _eye(70, 86) + _eye(116, 86) + _f('M87 98H99L93 105Z', '#c8242c') + _p('M93 105V110C91 116 84 116 82 112M93 110C95 116 102 116 104 112', w=4) + _p('M60 104L32 100M61 111L35 115M126 104L154 100M125 111L151 115', w=3)))

def duck():
    """A glazed duck off with a bowl of noodles."""
    body = 'M60 214C28 196 26 140 54 112C62 104 68 98 70 84C62 74 58 62 60 50C63 28 84 16 106 20C130 24 142 44 138 66C136 76 131 84 126 90C152 104 172 130 170 164C168 202 138 224 108 224C90 224 72 222 60 214Z'
    beak = 'M134 50C150 44 170 48 178 58C180 61 179 64 176 66C164 74 146 76 134 70Z'; tail = 'M52 190C36 192 22 184 14 170C28 172 38 166 46 156Z'
    bowl = 'M96 146H190C190 176 172 196 143 196C114 196 96 176 96 146Z'; legs = 'M84 222V244M124 222V244'
    B, H, D = '#a63d1a', '#dd7a35', '#7a2810'
    return _svg('duck', '2 6 212 262', _s(tail) + _s(body) + _s(beak) + _s(bowl) + _s('M62 252C66 240 104 240 106 252ZM110 252C114 240 152 240 154 252Z', 16) + _s('M168 140L198 92M156 140L182 88', 18) +
      _p('M84 222V244M124 222V244', w=16) + _p('M84 222V244M124 222V244', w=6, c='#f0a12c') + _p('M62 252C64 238 104 238 106 252ZM110 252C112 238 152 238 154 252Z', '#f0a12c') + _p(tail, B) + _p(body, B) + _f('M52 128C44 146 44 176 56 194C62 200 66 194 63 187C56 170 57 148 63 132C66 122 57 118 52 128Z', H) + _f('M76 38C70 45 68 54 70 62C72 67 78 65 78 60C77 53 79 47 83 43C87 38 81 33 76 38Z', H) +
      _p(beak, '#f0a12c') + _p('M138 61C150 63 162 62 170 59', w=4) + _eye(116, 50, 8) + ''  +
      _p('M72 88C86 98 108 100 126 91L128 101C110 112 84 110 68 98Z', '#c8242c') +
      _g('ck-stk', _p('M170 146L197 94M158 146L182 90', w=7) + _p('M170 146L197 94M158 146L182 90', w=0.1)) + _p('M104 146C104 128 118 132 122 138C126 124 142 124 146 136C152 126 168 128 172 138C180 134 184 140 183 146Z', '#f6d77d') + _p('M118 146C120 138 126 138 130 146M142 146C144 136 152 136 156 146', w=4) +
      _p(bowl, '#fff') + _f('M100 158H186C185 163 183 168 180 172H106C103 168 101 163 100 158Z', '#14508c') + _p('M58 142C64 128 84 130 92 142C100 154 106 162 118 168C124 172 122 182 114 182C92 184 62 176 58 142Z', H) + _p('M76 150C82 156 86 160 92 163', w=4, c=D))

def dog():
    """A tan soi dog in an orange rider's vest, pointing the way."""
    tail = 'M184 206C210 206 222 186 214 166'; body = 'M66 236C62 186 74 142 124 142C176 142 190 188 186 236Z'
    head = 'M74 66C72 40 96 22 124 22C152 22 176 40 174 66C173 76 176 84 174 96C170 124 150 140 124 140C98 140 78 124 74 96C72 84 75 76 74 66Z'
    ears = 'M84 40C66 26 50 34 46 58C44 76 50 92 60 92C72 90 78 70 90 54Z', 'M164 40C182 26 198 34 202 58C204 76 198 92 188 92C176 90 170 70 158 54Z'
    arm = 'M82 176C58 176 40 164 26 146'; vest = 'M86 152C96 146 108 142 124 142C140 142 152 146 164 152C174 164 180 182 182 206H66C68 182 74 164 86 152Z'
    T, M, O = '#d9a866', '#4a3527', '#f07d1a'
    feet = 'M78 228C78 216 112 216 112 230V240H72C70 234 72 228 78 228Z', 'M172 228C172 216 138 216 138 230V240H178C180 234 178 228 172 228Z'
    return _svg('dog', '2 8 240 246', _g('ck-tail', _p(tail, w=40, c='#fff')) + _s(body) + _s(head) + ''.join(map(_s, ears + feet)) + _p(arm, w=46, c='#fff') +
      _g('ck-tail', _tube(tail, T, 14)) + _p(body, T) + _p('M125 236V212', w=4) + _p(vest, O) + _f('M68 188H181L182 199H67Z', '#ffe9a8') + _p('M124 143V206', w=4) + _p('M106 146L124 164L142 146', T, 4.5) + ''.join(_p(f, T) for f in feet) + _p('M88 232V238M98 232V238M152 232V238M162 232V238', w=4) +
      _tube(arm, T, 19) + _p('M100 158C84 160 74 168 72 182C80 190 94 192 106 188', O) + _f('M98 162L112 156L112 186L100 186Z', O) + _p('M22 136L30 142M16 146L25 149', w=4) +
      ''.join(_p(e, M) for e in ears) + _p(head, T) + _f('M124 78C142 78 156 90 156 108C156 126 142 137 124 137C106 137 92 126 92 108C92 90 106 78 124 78Z', M) + _eye(100, 72, 8) + _eye(148, 72, 8) + _p('M90 56C95 51 102 51 107 55M141 55C146 51 153 51 158 56', w=4) +
      _p('M112 90C112 84 136 84 136 90C136 98 128 103 124 103C120 103 112 98 112 90Z', INK, 2) + _c(118, 90, 3, '#fff', 2) + _p('M124 103V111C120 119 110 118 107 112M124 111C128 119 138 118 141 112', w=4, c='#f3e4cf') + _p('M117 117C117 131 131 131 131 117Z', '#e98a8a', 3.5))

def gecko():
    """A house gecko holding on to the wall."""
    tail = 'M112 170C112 206 134 214 150 204C166 194 160 174 146 178'; body = 'M112 84C134 84 142 108 138 136C136 156 126 176 112 178C98 176 88 156 86 136C82 108 90 84 112 84Z'
    head = 'M112 14C136 14 152 32 150 56C148 78 132 92 112 92C92 92 76 78 74 56C72 32 88 14 112 14Z'
    L = 'M90 102C70 104 58 92 54 74', 'M134 102C154 104 166 92 170 74', 'M92 148C70 148 58 162 54 180', 'M132 148C154 148 166 162 170 180'
    toes = ((54, 72, 1), (170, 72, 1), (54, 182, -1), (170, 182, -1)); G, D, O = '#9cc3b2', '#5f9585', '#ee7a3a'
    def toe(x, y, s, w, c): return ''.join(f'<path d="M{x} {y}L{x+dx} {y-dy*s}" stroke="{c}" stroke-width="{w}" stroke-linecap="round" fill="none"/>' for dx, dy in ((-17, 5), (-9, 17), (6, 18), (16, 8)))
    return _svg('gecko', '18 4 188 226', _g('ck-tail', _p(tail, w=36, c='#fff')) + _s(body) + _s(head) + ''.join(_p(l, w=36, c='#fff') for l in L) + ''.join(toe(x, y, s, 28, '#fff') for x, y, s in toes) +
      _g('ck-tail', _tube(tail, G, 13)) + ''.join(toe(x, y, s, 15, INK) for x, y, s in toes) + ''.join(_tube(l, G, 13) for l in L) + ''.join(toe(x, y, s, 6.5, G) for x, y, s in toes) + _p(body, G) + ''.join(_c(x, y, r, O) for x, y, r in ((102, 112, 5), (122, 108, 4.5), (112, 128, 5.5), (100, 144, 4.5), (124, 144, 5), (112, 160, 4))) +
      _p(head, G) + _c(100, 26, 3.5, O) + _c(114, 22, 3, O) + _c(126, 28, 3.5, O) + _p('M74 50C70 34 92 30 96 46C98 60 78 64 74 50Z', '#ffd34d', 5) + _p('M150 50C154 34 132 30 128 46C126 60 146 64 150 50Z', '#ffd34d', 5) + f'<g class="ck-eye" style="transform-origin:86px 47px">{_c(86, 47, 3.4, INK, 9)}</g><g class="ck-eye" style="transform-origin:138px 47px">{_c(138, 47, 3.4, INK, 9)}</g>' + _p('M92 74C100 84 124 84 132 74', w=4.5) + _c(106, 62, 2.2, INK) + _c(118, 62, 2.2, INK))
