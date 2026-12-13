from kmk.keys import KC


def build_keymap():
    # The scanner visits PCB columns 0–9, then 12–21. Columns 10 and 11 have no pins.
    base = [
        # R0
        [
            KC.NO,  # C0
            KC.GRV,  # C1, SW1
            KC.N1,  # C2, SW2
            KC.N2,  # C3, SW3
            KC.N3,  # C4, SW4
            KC.N4,  # C5, SW5
            KC.N5,  # C6, SW6
            KC.N6,  # C7, SW7
            KC.NO,  # C8
            KC.NO,  # C9
            KC.NO,  # C12
            KC.NO,  # C13
            KC.N7,  # C14, SW8
            KC.N8,  # C15, SW9
            KC.N9,  # C16, SW10
            KC.N0,  # C17, SW11
            KC.MINS,  # C18, SW12
            KC.EQL,  # C19, SW13
            KC.BSPC,  # C20, SW14
            KC.NO,  # C21
        ],
        # R1
        [
            KC.TAB,  # C0, SW15
            KC.LALT,  # C1, SW16
            KC.Q,  # C2, SW17
            KC.W,  # C3, SW18
            KC.E,  # C4, SW19
            KC.R,  # C5, SW20
            KC.T,  # C6, SW21
            KC.NO,  # C7
            KC.NO,  # C8
            KC.LALT,  # C9, SW22
            KC.BSPC,  # C12, SW23
            KC.NO,  # C13
            KC.Y,  # C14, SW24
            KC.U,  # C15, SW25
            KC.I,  # C16, SW26
            KC.O,  # C17, SW27
            KC.P,  # C18, SW28
            KC.LBRC,  # C19, SW29
            KC.RBRC,  # C20, SW30
            KC.BSPC,  # C21, SW31
        ],
        # R2
        [
            KC.LCTL,  # C0, SW32
            KC.ESC,  # C1, SW33
            KC.A,  # C2, SW34
            KC.S,  # C3, SW35
            KC.D,  # C4, SW36
            KC.F,  # C5, SW37
            KC.G,  # C6, SW38
            KC.NO,  # C7
            KC.NO,  # C8
            KC.LGUI,  # C9, SW39
            KC.LGUI,  # C12, SW40
            KC.NO,  # C13
            KC.H,  # C14, SW41
            KC.J,  # C15, SW42
            KC.K,  # C16, SW43
            KC.L,  # C17, SW44
            KC.SCLN,  # C18, SW45
            KC.QUOT,  # C19, SW46
            KC.BSLS,  # C20, SW47
            KC.NO,  # C21
        ],
        # R3
        [
            KC.NO,  # C0
            KC.LSFT,  # C1, SW48
            KC.LSFT,  # C2, SW49
            KC.Z,  # C3, SW50
            KC.X,  # C4, SW51
            KC.C,  # C5, SW52
            KC.V,  # C6, SW53
            KC.B,  # C7, SW54
            KC.NO,  # C8
            KC.ESC,  # C9, SW55
            KC.ENT,  # C12, SW56
            KC.NO,  # C13
            KC.B,  # C14, SW57
            KC.N,  # C15, SW58
            KC.M,  # C16, SW59
            KC.COMM,  # C17, SW60
            KC.DOT,  # C18, SW61
            KC.SLSH,  # C19, SW62
            KC.ENT,  # C20, SW63
            KC.NO,  # C21
        ],
        # R4
        [
            KC.NO,  # C0
            KC.NO,  # C1, SW64
            KC.NO,  # C2, SW65
            KC.NO,  # C3
            KC.NO,  # C4
            KC.NO,  # C5, SW66
            KC.SPC,  # C6, SW67
            KC.MO(1),  # C7, SW68
            KC.NO,  # C8
            KC.NO,  # C9
            KC.NO,  # C12
            KC.MO(1),  # C13, SW69
            KC.SPC,  # C14, SW70
            KC.NO,  # C15, SW71
            KC.NO,  # C16
            KC.NO,  # C17
            KC.NO,  # C18, SW72
            KC.NO,  # C19, SW73
            KC.NO,  # C20
            KC.NO,  # C21
        ],
        # R5
        [
            KC.NO,  # C0
            KC.NO,  # C1
            KC.NO,  # C2
            KC.NO,  # C3
            KC.NO,  # C4
            KC.NO,  # C5
            KC.NO,  # C6, SW74
            KC.NO,  # C7, SW75
            KC.NO,  # C8, SW76
            KC.NO,  # C9, SW77
            KC.NO,  # C12
            KC.NO,  # C13, SW78
            KC.NO,  # C14, SW79
            KC.NO,  # C15, SW80
            KC.NO,  # C16
            KC.NO,  # C17
            KC.NO,  # C18
            KC.NO,  # C19
            KC.NO,  # C20
            KC.NO,  # C21
        ],
    ]
    fn = [
        # R0
        [
            KC.NO,  # C0
            KC.MJ_TOGGLE,  # C1, SW1
            KC.F1,  # C2, SW2
            KC.F2,  # C3, SW3
            KC.F3,  # C4, SW4
            KC.F4,  # C5, SW5
            KC.F5,  # C6, SW6
            KC.F6,  # C7, SW7
            KC.NO,  # C8
            KC.NO,  # C9
            KC.NO,  # C12
            KC.NO,  # C13
            KC.F7,  # C14, SW8
            KC.F8,  # C15, SW9
            KC.F9,  # C16, SW10
            KC.F10,  # C17, SW11
            KC.F11,  # C18, SW12
            KC.F12,  # C19, SW13
            KC.TRNS,  # C20, SW14
            KC.NO,  # C21
        ],
        # R1
        [
            KC.TRNS,  # C0, SW15
            KC.TRNS,  # C1, SW16
            KC.TRNS,  # C2, SW17
            KC.TRNS,  # C3, SW18
            KC.TRNS,  # C4, SW19
            KC.TRNS,  # C5, SW20
            KC.TRNS,  # C6, SW21
            KC.NO,  # C7
            KC.NO,  # C8
            KC.TRNS,  # C9, SW22
            KC.TRNS,  # C12, SW23
            KC.NO,  # C13
            KC.HOME,  # C14, SW24
            KC.PGDN,  # C15, SW25
            KC.PGUP,  # C16, SW26
            KC.END,  # C17, SW27
            KC.TRNS,  # C18, SW28
            KC.TRNS,  # C19, SW29
            KC.TRNS,  # C20, SW30
            KC.TRNS,  # C21, SW31
        ],
        # R2
        [
            KC.TRNS,  # C0, SW32
            KC.TRNS,  # C1, SW33
            KC.TRNS,  # C2, SW34
            KC.TRNS,  # C3, SW35
            KC.TRNS,  # C4, SW36
            KC.TRNS,  # C5, SW37
            KC.TRNS,  # C6, SW38
            KC.NO,  # C7
            KC.NO,  # C8
            KC.TRNS,  # C9, SW39
            KC.TRNS,  # C12, SW40
            KC.NO,  # C13
            KC.LEFT,  # C14, SW41
            KC.DOWN,  # C15, SW42
            KC.UP,  # C16, SW43
            KC.RGHT,  # C17, SW44
            KC.TRNS,  # C18, SW45
            KC.TRNS,  # C19, SW46
            KC.TRNS,  # C20, SW47
            KC.NO,  # C21
        ],
        # R3
        [
            KC.NO,  # C0
            KC.TRNS,  # C1, SW48
            KC.TRNS,  # C2, SW49
            KC.MPRV,  # C3, SW50
            KC.MPLY,  # C4, SW51
            KC.MNXT,  # C5, SW52
            KC.VOLD,  # C6, SW53
            KC.VOLU,  # C7, SW54
            KC.NO,  # C8
            KC.TRNS,  # C9, SW55
            KC.TRNS,  # C12, SW56
            KC.NO,  # C13
            KC.VOLU,  # C14, SW57
            KC.TRNS,  # C15, SW58
            KC.MUTE,  # C16, SW59
            KC.TRNS,  # C17, SW60
            KC.TRNS,  # C18, SW61
            KC.TRNS,  # C19, SW62
            KC.TRNS,  # C20, SW63
            KC.NO,  # C21
        ],
        # R4
        [
            KC.NO,  # C0
            KC.NO,  # C1, SW64
            KC.NO,  # C2, SW65
            KC.NO,  # C3
            KC.NO,  # C4
            KC.NO,  # C5, SW66
            KC.BSPC,  # C6, SW67
            KC.TRNS,  # C7, SW68
            KC.NO,  # C8
            KC.NO,  # C9
            KC.NO,  # C12
            KC.TRNS,  # C13, SW69
            KC.BSPC,  # C14, SW70
            KC.NO,  # C15, SW71
            KC.NO,  # C16
            KC.NO,  # C17
            KC.NO,  # C18, SW72
            KC.NO,  # C19, SW73
            KC.NO,  # C20
            KC.NO,  # C21
        ],
        # R5
        [
            KC.NO,  # C0
            KC.NO,  # C1
            KC.NO,  # C2
            KC.NO,  # C3
            KC.NO,  # C4
            KC.NO,  # C5
            KC.NO,  # C6, SW74
            KC.NO,  # C7, SW75
            KC.NO,  # C8, SW76
            KC.NO,  # C9, SW77
            KC.NO,  # C12
            KC.NO,  # C13, SW78
            KC.NO,  # C14, SW79
            KC.NO,  # C15, SW80
            KC.NO,  # C16
            KC.NO,  # C17
            KC.NO,  # C18
            KC.NO,  # C19
            KC.NO,  # C20
            KC.NO,  # C21
        ],
    ]
    return [[key for row in layer for key in row] for layer in (base, fn)]
