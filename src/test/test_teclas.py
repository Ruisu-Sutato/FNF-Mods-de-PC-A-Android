import unittest
from convertidores.teclas import Instrucciones

class Test_teclas(unittest.TestCase):

    def test_teclas(self):
        datos = {
                "song":{
                    "notes": [
                        {
                            "sectionNotes": [
                                [10, 2, 7],
                                [20, 5, 0],
                                [40, 0, 0, "Alt Animation"]
                            ],
                            "mustHitSection": True,
                            "altAnim": False,
				            "gfSection": False
                        },
                        {
                            "sectionNotes": [
                                [50, 2, 7],
                                [60, 5, 0],
                                [70, 0, 0, "Alt Animation"]
                            ],
                            "mustHitSection": False,
                            "altAnim": False,
                            "gfSection": False
                        },
                        {
                            "sectionNotes": [
                                [50, 2, 7],
                                [60, 5, 0],
                                [70, 0, 0]
                            ],
                            "mustHitSection": False,
                            "altAnim": True,
                            "gfSection": False
                        },
                        {
                            "sectionNotes": [
                                [50, 2, 7],
                                [60, 5, 0],
                                [70, 0, 0]
                            ],
                            "mustHitSection": False,
                            "altAnim": False,
                            "gfSection": True
                        },
                        {
                            "sectionNotes": [
                                [50, 2, 7],
                                [60, 5, 0],
                                [70, 0, 0]
                            ],
                            "mustHitSection": False,
                            "altAnim": True,
                            "gfSection": True
                        },
                        {
                            "sectionNotes": [],
                            "mustHitSection": False,
                            "altAnim": False,
                            "gfSection": False
                        },
                        {
                            "sectionNotes": [
                                [50, 2, 7, "dead"],
                                [60, 5, 0, "dead"],
                                [70, 0, 0, "dead"]
                            ],
                            "mustHitSection": True,
                            "altAnim": False,
                            "gfSection": False
                        }
                    ]
                }
            }

        notas, propiedades = Instrucciones(datos).convertir()

        resultado = [
            {"t" : 10, "d" : 2, "l" : 7},
            {"t" : 20, "d" : 5},
            {"t" : 40, "d" : 0, "k" : "alt"},
            {"t" : 50, "d" : 6, "l" : 7},
            {"t" : 60, "d" : 1},
            {"t" : 70, "d" : 4, "k" : "alt"},
            {"t" : 50, "d" : 6, "l" : 7, "k" : "alt"},
            {"t" : 60, "d" : 1, "k" : "alt"},
            {"t" : 70, "d" : 4, "k" : "alt"},
            {"t" : 50, "d" : 6, "l" : 7, "k" : "gf_sing"},
            {"t" : 60, "d" : 1, "k" : "gf_sing"},
            {"t" : 70, "d" : 4, "k" : "gf_sing"},
            {"t" : 50, "d" : 6, "l" : 7, "k" : "alt_gf_sing"},
            {"t" : 60, "d" : 1, "k" : "alt_gf_sing"},
            {"t" : 70, "d" : 4, "k" : "alt_gf_sing"},
            {"t" : 50, "d" : 2, "l" : 7, "k" : "dead"},
            {"t" : 60, "d" : 5, "k" : "dead"},
            {"t" : 70, "d" : 0, "k" : "dead"}
        ]

        self.assertEqual(notas, resultado)
        self.assertEqual(propiedades, {"player" : {"sing_alt" : True}, "oponente" :{"sing_alt" : True},"gf_sing" : {"sing" : True,"sing_alt" : True}})

    def test_alt_teclas(self):
        datos = {
            "song":{
                "notes": [
                    {
                        "sectionNotes": [
                            [10, 2, 7],
                            [20, 5, 0],
                            [40, 0, 0, "Alt Animation"]
                        ],
                        "mustHitSection": True,
                        "altAnim": False,
                        "gfSection": False,
                    },
                    {
                        "sectionNotes": [
                            [10, 2, 7],
                            [20, 5, 0],
                            [40, 0, 0, "Alt Animation"]
                        ],
                        "mustHitSection": True,
                        "altAnim": False,
                        "gfSection": True,
                    },
                ]
            }
        }

        _ ,propiedades = Instrucciones(datos).convertir()

        resultado = {
            "player" : {
                "sing_alt" : True
            },
            "oponente" :{
                "sing_alt" : False
            },
            "gf_sing" : {
                "sing" : True,
                "sing_alt" : True
            }
        }

        self.assertEqual(propiedades, resultado)

#python -m unittest discover -v