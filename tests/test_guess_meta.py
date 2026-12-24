import unittest

import lyrics_sync as ls


class TestGuessMeta(unittest.TestCase):
    def test_song_directly_in_generic_folder(self):
        self.assertEqual(
            ls.guess_meta("/home/anna/Music/Morning Light.mp3")[:2],
            ("", "Morning Light"),
        )
        self.assertEqual(
            ls.guess_meta("/home/anna/Downloads/Morning Light.mp3")[:2],
            ("", "Morning Light"),
        )

    def test_artist_album_song_structure(self):
        self.assertEqual(
            ls.guess_meta("/home/anna/Music/Some Artist/Some Album/Song.mp3")[:2],
            ("Some Artist", "Song"),
        )


if __name__ == "__main__":
    unittest.main()
