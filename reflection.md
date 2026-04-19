# Reflection Comparisons

## Profile Pair Comparisons

- High-Energy Pop vs Chill Lofi:
  High-Energy Pop favors danceable, high-valence songs with strong energy (for example pop and afrobeats tracks). Chill Lofi shifts toward lower-energy, more acoustic songs. This makes sense because the energy and acousticness targets pull in opposite directions.

- High-Energy Pop vs Deep Intense Rock:
  Both profiles value high energy, so energetic songs can overlap. The difference is that rock/intense preferences push heavier tracks upward, while pop/happy preferences reward brighter valence and danceability.

- Chill Lofi vs Deep Intense Rock:
  Chill Lofi prefers calm, low-tempo songs with higher acousticness, while Deep Intense Rock prefers fast, high-energy songs with intense mood. The recommendations diverge strongly, showing that mood + energy weights are doing meaningful separation.

- Deep Intense Rock vs Edge Case (Pop + Sad + High Energy):
  The edge case profile still surfaces energetic songs, but with a pop bias. This reveals a limitation: conflicting emotional preferences can be overshadowed by energy and genre points.

## What Changed and Why

- Adding tempo, valence, danceability, and acousticness made rankings more nuanced than genre+mood alone.
- The system became better at separating songs that share a genre but have different vibe signatures.
- A remaining issue is that small data size and fixed weights can repeatedly favor a few high-energy songs.
