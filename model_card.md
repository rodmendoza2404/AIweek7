# 🎧 Model Card: Music Recommender Simulation

## 1. Model Name

VibeBridge 1.0

---

## 2. Intended Use

This model suggests top songs from a small catalog based on a user taste profile. It is designed for classroom exploration of recommendation logic, not for real-world deployment. It assumes users can be represented by a few feature targets such as preferred genre, mood, and energy.

---

## 3. How the Model Works

Each song has features such as genre, mood, energy, tempo, valence, danceability, and acousticness. The user profile stores preferred targets for a subset of those features.

The model gives points for exact category matches and closeness bonuses for numeric features. Genre and mood add fixed points. Energy and other numeric features add more points when the song value is close to the user target. After all songs are scored, the model sorts by score and returns the top 5.

Compared with the starter logic, this version adds:

- Real CSV loading with numeric conversions
- Weighted scoring with explainable reasons
- Ranking-based recommendation output
- Multi-profile CLI evaluation

---

## 4. Data

The dataset is `data/songs.csv` with 18 songs (expanded from 10). It includes genres such as pop, lofi, rock, ambient, jazz, synthwave, indie pop, rnb, metal, country, k-pop, classical, afrobeats, and house.

Moods include happy, chill, intense, focused, moody, relaxed, nostalgic, excited, calm, joyful, euphoric, and meditative.

Missing dimensions include lyrics, language, artist popularity, cultural context, and listening history. Because of this, the model captures only a narrow slice of taste.

---

## 5. Strengths

- Transparent scoring: every recommendation includes reasons.
- Works well for clearly defined profiles such as Chill Lofi and Deep Intense Rock.
- Numeric closeness (energy and tempo) helps distinguish songs within similar genres.
- Easy to tune and debug because all weights are explicit.

---

## 6. Limitations and Bias

The model can over-prioritize genres with stronger weight values. High-energy songs can appear frequently even when emotional fit (valence or mood) is weak. With a small catalog, repeated artists/genres may dominate outcomes, which can create filter-bubble behavior and reduce diversity.

Users with mixed or conflicting tastes are not represented well because preferences are compressed into a single target point. This can unfairly favor users whose taste matches the dataset distribution.

---

## 7. Evaluation

I tested four profiles in the CLI:

- High-Energy Pop
- Chill Lofi
- Deep Intense Rock
- Edge Case: Happy + Very Sad Energy Conflict

I checked whether top recommendations matched intuitive genre/mood/energy expectations and whether explanations made sense. I also ran unit tests for the OOP recommender behavior.

Surprise: the edge case profile still returned energetic songs near the top even when valence was low, showing how energy can dominate unless carefully balanced.

---

## 8. Future Work

- Add diversity regularization so top 5 recommendations are not all near-duplicates.
- Add feedback loops using likes/skips to adapt weights over time.
- Support multi-vector user tastes (for example, workout mode vs study mode).
- Include artist novelty controls to prevent repeated artist dominance.

---

## 9. Personal Reflection

The biggest learning moment was seeing how a simple weighted formula can feel surprisingly "smart" while still being very brittle. Small coefficient changes can produce very different rankings, which means recommendation quality is sensitive to human design decisions.

AI assistance was useful for brainstorming profiles and implementation speed, but I had to verify logic and outputs manually. This project changed how I view real music apps: even when recommendations feel natural, they are still products of explicit trade-offs in data, objectives, and weighting choices.
