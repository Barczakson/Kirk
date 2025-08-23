from .notes_manager import NoteManager  # noqa: F401

note_manager = NoteManager()

# Eksportujemy metody jako gotowe narzędzia
__all__ = [
    'write_note',
    'list_notes', 
    'search_notes',
    'read_note'
]

# Eksportujemy metody dla łatwego importu
write_note = note_manager.write_note
list_notes = note_manager.list_notes
search_notes = note_manager.search_notes
read_note = note_manager.read_note