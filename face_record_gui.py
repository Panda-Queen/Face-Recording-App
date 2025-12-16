import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox

# colors & fonts
BG = "#1e1e2f"
FG = "#e1bee7"
BTN_BG = "#4caf50"
BTN_ACTIVE = "#388e3c"
BTN_FG = "purple"
TITLE_FONT = ("Segoe UI", 16, "bold")
BTN_FONT = ("Segoe UI", 14, "bold")


def get_user_name_dialog():
    """Standalone name dialog - creates its own Tk instance"""
    user_name = None

    def on_ok():
        nonlocal user_name
        user_name = entry.get().strip()
        if user_name:
            dialog.quit()
            dialog.destroy()
        else:
            error_label.config(text="Name cannot be empty.")

    def on_cancel():
        nonlocal user_name
        user_name = None
        dialog.quit()
        dialog.destroy()

    dialog = tk.Tk()
    dialog.title("Enter Your Name")
    dialog.configure(bg="#1e1e2f")
    dialog.geometry("360x160")
    dialog.resizable(False, False)
    dialog.eval('tk::PlaceWindow . center')

    style = ttk.Style(dialog)
    style.theme_use('clam')
    style.configure('Dark.TButton',
                    background='#4caf50',
                    foreground='white',
                    font=('Segoe UI', 12, 'bold'),
                    padding=6)
    style.map('Dark.TButton',
              background=[('active', '#388e3c')],
              foreground=[('active', 'white')])

    style.configure('Red.TButton',
                    background='#b33a3a',
                    foreground='white',
                    font=('Segoe UI', 12, 'bold'),
                    padding=6)
    style.map('Red.TButton',
              background=[('active', '#7a2626')],
              foreground=[('active', 'white')])

    label = tk.Label(dialog, text="Please enter your name:", fg="#f0f0f5", bg="#1e1e2f",
                     font=("Segoe UI", 14))
    label.pack(pady=(20, 10))

    entry = tk.Entry(dialog, font=("Segoe UI", 14), bg="#2f3659", fg="white", insertbackground="white",
                     justify="center", relief="flat")
    entry.pack(pady=(0, 10), padx=40, fill='x')
    entry.focus_set()
    entry.bind('<Return>', lambda e: on_ok())

    error_label = tk.Label(dialog, text="", fg="#ff5555", bg="#1e1e2f", font=("Segoe UI", 12))
    error_label.pack()

    button_frame = tk.Frame(dialog, bg="#1e1e2f")
    button_frame.pack(pady=10)

    btn_ok = ttk.Button(button_frame, text="OK", command=on_ok, style='Dark.TButton')
    btn_ok.pack(side="left", padx=15)

    btn_cancel = ttk.Button(button_frame, text="Cancel", command=on_cancel, style='Red.TButton')
    btn_cancel.pack(side="left", padx=15)

    dialog.mainloop()
    return user_name


def run_face_recording(user_name, output_dir):
    """Run face recording in a separate process"""
    from face_record import record_face_images, create_folder

    create_folder(output_dir)
    print(f"\n{'=' * 70}")
    print(f"Starting face recording for: {user_name}")
    print(f"Output directory: {output_dir}")
    print(f"Absolute path: {os.path.abspath(output_dir)}")
    print(f"{'=' * 70}\n")

    record_face_images(output_dir, user_name, max_images=100, total_time=25, face_id_style=True)

    # Verify files were saved
    saved_files = [f for f in os.listdir(output_dir) if f.startswith(user_name)]
    print(f"\n{'=' * 70}")
    print(f"Recording completed for {user_name}!")
    print(f"Files saved: {len(saved_files)}")
    print(f"Location: {output_dir}")
    print(f"{'=' * 70}\n")


def run_face_recognition():
    """Run face recognition"""
    from face_record import recognize_face_and_get_name

    print("\nStarting face recognition...")
    name = recognize_face_and_get_name()
    return name


def run_attendance():
    """Run attendance recording"""
    from face_record import recognize_face_and_get_name, add_attendance, show_recognized_face

    print("\nStarting attendance...")
    name = recognize_face_and_get_name()
    if name:
        add_attendance(name)
        show_recognized_face(name)
    return name


def main_window():
    root = tk.Tk()
    root.title("Face Recognition & Attendance")
    root.configure(bg=BG)
    root.geometry("360x260")
    root.eval('tk::PlaceWindow . center')
    root.resizable(False, False)

    # Force all tk.Button colors
    root.option_add("*Button.background", BTN_BG)
    root.option_add("*Button.activeBackground", BTN_ACTIVE)
    root.option_add("*Button.foreground", BTN_FG)
    root.option_add("*Button.activeForeground", BTN_FG)

    container = tk.Frame(root, bg=BG)
    container.pack(expand=True)

    tk.Label(
        container,
        text="Face Recognition & Attendance",
        bg=BG, fg=FG,
        font=TITLE_FONT
    ).pack(pady=(0, 12))

    def add_btn(text, cmd):
        btn = tk.Button(
            container,
            text=text,
            command=cmd,
            font=BTN_FONT,
            relief="flat",
            highlightthickness=0,
            width=20, height=1
        )
        btn.pack(pady=4)
        return btn

    def on_record():
        print("\n" + "=" * 70)
        print("RECORD FACE - Starting...")
        print("=" * 70)

        # Step 1: Destroy main window
        root.quit()
        root.destroy()

        # Step 2: Get name (new Tk instance)
        name = get_user_name_dialog()

        if not name:
            print("Name entry cancelled")
            # Restart the GUI
            main_window()
            return

        print(f"Name entered: {name}")

        # Step 3: Use the CORRECT path from your face_record.py
        # This matches the path in your working face_record.py
        base_dir = "/Users/queenlatifa/Desktop/Face_Image_Recording/face_dataset"
        output_dir = os.path.join(base_dir, "all_images")

        print(f"Target directory: {output_dir}")

        try:
            run_face_recording(name, output_dir)

            # Show success message
            success_root = tk.Tk()
            success_root.withdraw()
            messagebox.showinfo("Success",
                                f"Face recording completed for {name}!\n\n"
                                f"Images saved to:\n{output_dir}")
            success_root.destroy()

        except Exception as e:
            print(f"ERROR: {e}")
            import traceback
            traceback.print_exc()

            error_root = tk.Tk()
            error_root.withdraw()
            messagebox.showerror("Error", f"Recording failed:\n{str(e)}")
            error_root.destroy()

        # Restart GUI
        main_window()

    def on_recognize():
        print("\n" + "=" * 70)
        print("RECOGNIZE FACE - Starting...")
        print("=" * 70)

        root.quit()
        root.destroy()

        try:
            name = run_face_recognition()

            msg_root = tk.Tk()
            msg_root.withdraw()
            if not name:
                messagebox.showinfo("Result", "No face recognized.")
            else:
                messagebox.showinfo("Result", f"Recognized: {name}")
            msg_root.destroy()

        except Exception as e:
            print(f"ERROR: {e}")
            import traceback
            traceback.print_exc()

            error_root = tk.Tk()
            error_root.withdraw()
            messagebox.showerror("Error", f"Recognition failed:\n{str(e)}")
            error_root.destroy()

        main_window()

    def on_attend():
        print("\n" + "=" * 70)
        print("ADD ATTENDANCE - Starting...")
        print("=" * 70)

        root.quit()
        root.destroy()

        try:
            name = run_attendance()

            msg_root = tk.Tk()
            msg_root.withdraw()
            if not name:
                messagebox.showinfo("Attendance", "No face recognized; attendance not recorded.")
            else:
                messagebox.showinfo("Success", f"Attendance recorded for {name}!")
            msg_root.destroy()

        except Exception as e:
            print(f"ERROR: {e}")
            import traceback
            traceback.print_exc()

            error_root = tk.Tk()
            error_root.withdraw()
            messagebox.showerror("Error", f"Attendance failed:\n{str(e)}")
            error_root.destroy()

        main_window()

    add_btn("Record Face", on_record)
    add_btn("Recognize Face", on_recognize)
    add_btn("Add Attendance", on_attend)

    root.mainloop()


if __name__ == "__main__":
    main_window()