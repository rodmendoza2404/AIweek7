from typing import List, Dict, Tuple, Optional
from dataclasses import dataclass
import csv

@dataclass
class Song:
    """
    Represents a song and its attributes.
    Required by tests/test_recommender.py
    """
    id: int
    title: str
    artist: str
    genre: str
    mood: str
    energy: float
    tempo_bpm: float
    valence: float
    danceability: float
    acousticness: float

@dataclass
class UserProfile:
    """
    Represents a user's taste preferences.
    Required by tests/test_recommender.py
    """
    favorite_genre: str
    favorite_mood: str
    target_energy: float
    likes_acoustic: bool

class Recommender:
    """
    OOP implementation of the recommendation logic.
    Required by tests/test_recommender.py
    """
    def __init__(self, songs: List[Song]):
        self.songs = songs

    def recommend(self, user: UserProfile, k: int = 5) -> List[Song]:
        scored = sorted(
            self.songs,
            key=lambda song: self._score_song_obj(user, song),
            reverse=True,
        )
        return scored[:k]

    def explain_recommendation(self, user: UserProfile, song: Song) -> str:
        _, reasons = self._score_song_obj(user, song, include_reasons=True)
        return "; ".join(reasons)

    def _score_song_obj(
        self,
        user: UserProfile,
        song: Song,
        include_reasons: bool = False,
    ) -> float | Tuple[float, List[str]]:
        score = 0.0
        reasons: List[str] = []

        if song.genre.lower() == user.favorite_genre.lower():
            score += 2.0
            reasons.append("genre match (+2.0)")

        if song.mood.lower() == user.favorite_mood.lower():
            score += 1.0
            reasons.append("mood match (+1.0)")

        energy_gap = abs(song.energy - user.target_energy)
        energy_points = max(0.0, 2.0 * (1.0 - energy_gap))
        score += energy_points
        reasons.append(f"energy closeness (+{energy_points:.2f})")

        if user.likes_acoustic:
            if song.acousticness >= 0.6:
                score += 0.8
                reasons.append("acoustic preference match (+0.8)")
        else:
            if song.acousticness <= 0.4:
                score += 0.8
                reasons.append("low acoustic preference match (+0.8)")

        if include_reasons:
            return score, reasons
        return score

def load_songs(csv_path: str) -> List[Dict]:
    """
    Loads songs from a CSV file.
    Required by src/main.py
    """
    songs: List[Dict] = []
    with open(csv_path, mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            songs.append(
                {
                    "id": int(row["id"]),
                    "title": row["title"],
                    "artist": row["artist"],
                    "genre": row["genre"],
                    "mood": row["mood"],
                    "energy": float(row["energy"]),
                    "tempo_bpm": float(row["tempo_bpm"]),
                    "valence": float(row["valence"]),
                    "danceability": float(row["danceability"]),
                    "acousticness": float(row["acousticness"]),
                }
            )
    return songs

def score_song(user_prefs: Dict, song: Dict) -> Tuple[float, List[str]]:
    """
    Scores a single song against user preferences.
    Required by recommend_songs() and src/main.py
    """
    score = 0.0
    reasons: List[str] = []

    pref_genre = str(user_prefs.get("genre", "")).lower()
    pref_mood = str(user_prefs.get("mood", "")).lower()
    target_energy = float(user_prefs.get("energy", 0.5))

    if song["genre"].lower() == pref_genre and pref_genre:
        score += 2.0
        reasons.append("genre match (+2.0)")

    if song["mood"].lower() == pref_mood and pref_mood:
        score += 1.0
        reasons.append("mood match (+1.0)")

    energy_gap = abs(float(song["energy"]) - target_energy)
    energy_points = max(0.0, 2.0 * (1.0 - energy_gap))
    score += energy_points
    reasons.append(f"energy closeness (+{energy_points:.2f})")

    if "valence" in user_prefs:
        valence_gap = abs(float(song["valence"]) - float(user_prefs["valence"]))
        valence_points = max(0.0, 1.2 * (1.0 - valence_gap))
        score += valence_points
        reasons.append(f"valence closeness (+{valence_points:.2f})")

    if "danceability" in user_prefs:
        dance_gap = abs(float(song["danceability"]) - float(user_prefs["danceability"]))
        dance_points = max(0.0, 1.0 * (1.0 - dance_gap))
        score += dance_points
        reasons.append(f"danceability closeness (+{dance_points:.2f})")

    if "acousticness" in user_prefs:
        acoustic_gap = abs(float(song["acousticness"]) - float(user_prefs["acousticness"]))
        acoustic_points = max(0.0, 0.8 * (1.0 - acoustic_gap))
        score += acoustic_points
        reasons.append(f"acousticness closeness (+{acoustic_points:.2f})")

    if "tempo_bpm" in user_prefs:
        tempo_gap = abs(float(song["tempo_bpm"]) - float(user_prefs["tempo_bpm"]))
        tempo_points = max(0.0, 0.6 * (1.0 - min(tempo_gap, 100.0) / 100.0))
        score += tempo_points
        reasons.append(f"tempo closeness (+{tempo_points:.2f})")

    return score, reasons

def recommend_songs(user_prefs: Dict, songs: List[Dict], k: int = 5) -> List[Tuple[Dict, float, str]]:
    """
    Functional implementation of the recommendation logic.
    Required by src/main.py
    """
    scored_songs: List[Tuple[Dict, float, str]] = []

    for song in songs:
        score, reasons = score_song(user_prefs, song)
        explanation = "; ".join(reasons)
        scored_songs.append((song, score, explanation))

    ranked = sorted(scored_songs, key=lambda item: item[1], reverse=True)
    return ranked[:k]
