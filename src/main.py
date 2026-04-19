"""
Command line runner for the Music Recommender Simulation.

This file helps you quickly run and test your recommender.

You will implement the functions in recommender.py:
- load_songs
- score_song
- recommend_songs
"""

from .recommender import load_songs, recommend_songs


def run_profile(profile_name: str, user_prefs: dict, songs: list, k: int = 5) -> None:
    recommendations = recommend_songs(user_prefs, songs, k=k)

    print(f"\n=== {profile_name} ===")
    print(f"Prefs: {user_prefs}")
    print("Top recommendations:")

    for rank, rec in enumerate(recommendations, start=1):
        song, score, explanation = rec
        print(f"{rank}. {song['title']} by {song['artist']}")
        print(f"   Score: {score:.2f}")
        print(f"   Why: {explanation}")


def main() -> None:
    songs = load_songs("data/songs.csv")
    print(f"Loaded songs: {len(songs)}")

    # Diverse evaluation profiles
    profiles = {
        "High-Energy Pop": {
            "genre": "pop",
            "mood": "happy",
            "energy": 0.88,
            "danceability": 0.85,
            "valence": 0.82,
        },
        "Chill Lofi": {
            "genre": "lofi",
            "mood": "chill",
            "energy": 0.35,
            "acousticness": 0.85,
            "tempo_bpm": 78,
        },
        "Deep Intense Rock": {
            "genre": "rock",
            "mood": "intense",
            "energy": 0.92,
            "tempo_bpm": 145,
            "valence": 0.45,
        },
        "Edge Case: Happy + Very Sad Energy Conflict": {
            "genre": "pop",
            "mood": "sad",
            "energy": 0.90,
            "valence": 0.20,
        },
    }

    for name, prefs in profiles.items():
        run_profile(name, prefs, songs, k=5)


if __name__ == "__main__":
    main()
