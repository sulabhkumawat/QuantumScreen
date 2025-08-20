import tkinter as tk

def main():
    # Create the main window
    root = tk.Tk()
    root.title("Black Screen")
    
    # Set the size of the window (you can adjust it)
    root.geometry("800x600")

    # Set the background color to black
    root.configure(bg="black")

    # Optional: Remove window decorations (borderless fullscreen)
    # root.overrideredirect(True)  # Uncomment for borderless
    # root.attributes('-fullscreen', True)  # Uncomment for fullscreen

    # Start the GUI event loop
    root.mainloop()

if __name__ == "__main__":
    main()
