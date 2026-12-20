ALT_SCRIPT = "import funkin.play.character.SparrowCharacter;\n\n"\
"class NOMBRE_CLASS extends SparrowCharacter\n"\
"{\n"\
"    function new()\n"\
"    {\n"\
"        super('NOMBRE_PERSONAJE');\n"\
"    }\n"\
"   public function onNoteHit(event)\n"\
"    {\n"\
"        switch (event.note.kind)\n"\
"        {\n"\
"// CASE_REMPLAZA"\
"        }\n"\
"\n"\
"        super.onNoteHit(event);\n"\
"    }\n" \
"// FUNCTION_REMPLAZA\n"\
"}"

CASE_ALT =  "            case 'alt':\n"\
            "                if (/*!*/event.note.mustPress) return;\n"\
            "                holdTimer = 0;\n"\
            "                this.playSingAnimation(event.note.noteData.getDirection(), false, 'alt');\n"\
            "                return\n;"\
"                // CASE_REMPLAZA\n"

CASE_GF_SING_PLAYER =  "        case 'gf_sing':\n"\
"           //no hace nada :)\n"\
"           return;\n"\
"// CASE_REMPLAZA\n"

CASE_GF_SING =  "        case 'gf_sing':\n"\
"           holdTimer = 0;\n"\
"           this.playSingAnimation(event.note.noteData.getDirection(), false, false);\n"\
"           return;\n"\
"// CASE_REMPLAZA\n"

FUNCION_ONNOTEMISS = "\n\n  function onNoteMiss(event:NoteScriptEvent)\n"\
" {\n"\
"       switch (event.note.kind)\n"\
"        {\n"\
"        case 'gf_sing':\n"\
"           holdTimer = 0;\n"\
"           this.playSingAnimation(event.note.noteData.getDirection(), true, false);\n"\
"           return;\n"\
"        }\n"\
"        super.onNoteMiss(event);\n"\
" }"
"// FUNCTION_REMPLAZA\n"\

FUNCION_ONNOTEMISS_PLAYER = "\n\n  function onNoteMiss(event:NoteScriptEvent)\n"\
" {\n"\
"       switch (event.note.kind)\n"\
"        {\n"\
"        case 'gf_sing':\n"\
"        // No hace nada :)\n"\
"           return;\n"\
"        }\n"\
"        super.onNoteMiss(event);\n"\
" }"
"// FUNCTION_REMPLAZA\n"\

ALT_NOTEKINDS = "import funkin.play.notes.notekind.NoteKind;\n\n"\
"class AltNoteKind extends NoteKind\n"\
"{\n"\
"  public function new()\n"\
"  {\n"\
"    super('alt', 'animaciónes de alt');\n"\
"  }\n"\
"}"

EVENTO_ALT_IDLE = "import funkin.play.event.SongEvent;\n"\
"import funkin.play.PlayState;\n"\
"import funkin.modding.events.SongRetryEvent;\n\n"\
"class eventoAltIdle extends SongEvent\n"\
"{\n"\
"   public function new()\n"\
"   {\n"\
"       super('alt_idle');\n"\
"   }\n\n"\
"   var objetivo:String;\n"\
"   var animacion:String;\n\n"\
"   public override function handleEvent(data:SongEventData):Void\n"\
"   {\n"\
"       objetivo = data.getString('v1') ?? '0';\n"\
"       animacion = data.getString('v2') ?? '';\n\n"\
"       switch(objetivo)\n"\
"       {\n"\
"            case '0': PlayState.instance?.currentStage?.getDad()?.idleSuffix = animacion;\n"\
"            case '1': PlayState.instance?.currentStage?.getGirlfriend()?.idleSuffix = animacion;\n"\
"            case '2': PlayState.instance?.currentStage?.getBoyfriend()?.idleSuffix = animacion;\n"\
"       }\n"\
"   }\n\n"\
"   override function onSongRetry(event:SongRetryEvent)\n" \
"   {\n" \
"       PlayState.instance?.currentStage?.getDad()?.idleSuffix = '';\n"\
"       PlayState.instance?.currentStage?.getGirlfriend()?.idleSuffix = '';\n"\
"       PlayState.instance?.currentStage?.getBoyfriend()?.idleSuffix = '';\n"\
"   }\n"\
"}"