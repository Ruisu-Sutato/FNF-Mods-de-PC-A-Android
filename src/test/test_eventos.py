import unittest
from convertidores.eventos import Evento

class Test_evento(unittest.TestCase):

    def test_evento(self):
        datos =  {
                "song":{
                    "notes": [
                        {
                            "sectionNotes": [
                                [10, 2, 7],
                            ],
                            "mustHitSection": True,
                            "altAnim": False,
                            "gfSection": False,
                        },
                        {
                        "sectionNotes": [
                            [20, 2, 7],
                        ],
                        "mustHitSection": False,
                        "altAnim": False,
                        "gfSection": False,
                    },
                    ]
                }
        }
        eventos = {"song": {
            "events": [
                [30, [["Add Camera Zoom", "0.0050", "0.02"]]],
                [40, [["Add Camera Zoom", "0.0020", "0.00"]]],
                [40, [["Play Animation", "hey", "BF"]]],
                [50, [["Alt Idle Animation", "BF", "-alt"]]],
                [60, [["Hey!", "", ""]]],
                [100, [["Este", "Evento", "No", "Existe", "jjj"]]],
            ]
        }
        }

        respuesta = [
            { "t": 10,"e": "FocusCamera", "v": { "char": 0 , "x": 0, "y": 0 }},
            { "t": 20,"e": "FocusCamera", "v": { "char": 1 , "x": 0, "y": 0 }},
            {"t" : 30, "e" : "ZoomCamera","v" : { "duration": 0.02, "ease": "expoOut", "mode": "stage", "zoom":  1.005 }},
            {"t" : 40, "e" : "ZoomCamera","v" : { "duration": 0.0, "ease": "expoOut", "mode": "stage", "zoom":  1.002 }},
            {"t": 40 ,"e": "PlayAnimation", "v": { "anim": "hey", "force": True, "target": "bf"}},
            {"t" : 50, "e" : "alt_idle", "v" : { "v1": "2", "v2":  "-alt"}},
            {"t": 60, "e": "PlayAnimation", "v": { "anim": "hey", "force": True, "target": "bf"}},
            {"t" : 100, "e" : "Este", "v" : {"v1" : "Evento", "v2" : "No", "v3" : "Existe", "v4" : "jjj"}}
        ]

        eventos_A , idle = Evento(datos, eventos).convertir()

        
        self.assertEqual(eventos_A, respuesta)
        self.assertEqual(idle, True)
