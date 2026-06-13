import tkinter as tk
import sentiment
import mood_data
import poem_gen
import random

def show_mood():
    text = text_entry.get()
    emotion = sentiment.detect_emotion(text)
    colors = mood_data.EMOTION_COLORS[emotion]
    
    # Clear canvas
    canvas.delete("all")
    
    # Draw color rectangles
    rect_width = 150
    rect_height = 200
    for i, color in enumerate(colors):
        x1 = 20 + i * 180
        y1 = 20
        x2 = x1 + rect_width
        y2 = y1 + rect_height
        canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline="")
    
    # Generate and display poem
    poem = poem_gen.generate_poem(emotion)
    canvas.create_text(340, 250, text=poem, width=500, font=("Arial", 11), justify="center")
    
    # Get Spotify vibe
    vibe = random.choice(mood_data.SPOTIFY_VIBES[emotion])
    canvas.create_text(340, 350, text=f"Playlist vibe: {vibe}", font=("Arial", 12, "bold"))
    
    # Clear input
    text_entry.delete(0, tk.END)

root = tk.Tk()
root.title("Emotion Mood Board")
root.geometry("700x500")

text_entry = tk.Entry(root, width=50, font=("Arial", 12))
text_entry.pack(pady=10)

analyze_button = tk.Button(root, text="Show Mood", command=show_mood)
analyze_button.pack(pady=5)

canvas = tk.Canvas(root, width=680, height=400, bg="white")
canvas.pack(pady=10)

root.mainloop()