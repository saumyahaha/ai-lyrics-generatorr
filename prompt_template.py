def generate_prompt(genre, mood, topic, style):
    return f"""
    Write a {genre} song with a {mood} mood about {topic} in {style} style.

    Structure:
    - Verse 1
    - Chorus
    - Verse 2
    - Chorus

    Make the lyrics creative, emotional, and engaging.
    Use rhyming and natural flow.
    """