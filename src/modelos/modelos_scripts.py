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
"            case 'alt':\n"\
"                holdTimer = 0;\n"\
"                this.playSingAnimation(event.note.noteData.getDirection(), false, 'alt');\n"\
"                this.idleSuffix = '-alt';\n"\
"                return;\n"\
"        }\n"\
"\n"\
"        super.onNoteHit(event);\n"\
"    }\n"\
"}"

ALT_NOTEKINDS = "import funkin.play.notes.notekind.NoteKind;\n\n"\
"class AltNoteKind extends NoteKind\n"\
"{\n"\
"  public function new()\n"\
"  {\n"\
"    super('alt', 'animación alterna');\n"\
"  }\n"\
"}"