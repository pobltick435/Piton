import json
import time
import threading
from datetime import datetime
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
from pynput import mouse, keyboard
from pynput.mouse import Button, Listener as MouseListener
from pynput.keyboard import Key, Listener as KeyboardListener, GlobalHotKeys
import sys


class MouseRecorder:
    def __init__(self):
        self.events = []
        self.recording = False
        self.playing = False
        self.start_time = None
        self.mouse_listener = None
        self.keyboard_listener = None
        self.hotkey_listener = None
        
        # Default key bindings
        self.key_bindings = {
            'record_toggle': 'f9',
            'play_toggle': 'f10'
        }
        
        # Playback mode (can be switched easily)
        self.playback_mode = 'once'  # 'once' or 'cycle'
        
        # Recording mode (what to capture)
        self.recording_mode = 'both'  # 'mouse', 'keyboard', 'both'
        
        # Setup global hotkeys
        self.setup_hotkeys()
        
        # Setup dark theme
        self.setup_dark_theme()
        
        # Create GUI
        self.setup_gui()
        
    def setup_dark_theme(self):
        """Setup dark theme for the application"""
        # Dark theme colors
        self.colors = {
            'bg': '#2b2b2b',           # Dark background
            'fg': '#ffffff',           # White text
            'select_bg': '#404040',    # Selection background
            'select_fg': '#ffffff',    # Selection text
            'entry_bg': '#404040',     # Entry background
            'entry_fg': '#ffffff',     # Entry text
            'button_bg': '#404040',    # Button background
            'button_fg': '#ffffff',    # Button text
            'frame_bg': '#353535',     # Frame background
            'accent': '#0078d4',       # Accent color (blue)
            'accent_hover': '#106ebe', # Accent hover
            'success': '#107c10',      # Success green
            'warning': '#ff8c00',      # Warning orange
            'error': '#d13438'         # Error red
        }
    
    def setup_gui(self):
        self.root = tk.Tk()
        self.root.title("Mouse & Keyboard Action Recorder & Player")
        self.root.geometry("750x650")
        
        # Apply dark theme to root window
        self.root.configure(bg=self.colors['bg'])
        
        # Configure ttk styles for dark theme
        self.style = ttk.Style()
        
        # Configure dark theme styles
        self.style.theme_use('clam')
        
        # Configure various widget styles
        self.style.configure('TFrame', background=self.colors['bg'])
        self.style.configure('TLabelFrame', background=self.colors['bg'], foreground=self.colors['fg'])
        self.style.configure('TLabelFrame.Label', background=self.colors['bg'], foreground=self.colors['fg'])
        self.style.configure('TLabel', background=self.colors['bg'], foreground=self.colors['fg'])
        
        # Button styles
        self.style.configure('TButton', 
                           background=self.colors['button_bg'],
                           foreground=self.colors['button_fg'],
                           borderwidth=1,
                           focuscolor='none')
        self.style.map('TButton',
                      background=[('active', self.colors['accent_hover']),
                                ('pressed', self.colors['accent'])])
        
        # Entry styles
        self.style.configure('TEntry',
                           fieldbackground=self.colors['entry_bg'],
                           background=self.colors['entry_bg'],
                           foreground=self.colors['entry_fg'],
                           borderwidth=1,
                           insertcolor=self.colors['fg'])
        
        # Spinbox styles
        self.style.configure('TSpinbox',
                           fieldbackground=self.colors['entry_bg'],
                           background=self.colors['entry_bg'],
                           foreground=self.colors['entry_fg'],
                           borderwidth=1,
                           insertcolor=self.colors['fg'])
        
        # Radiobutton styles
        self.style.configure('TRadiobutton',
                           background=self.colors['bg'],
                           foreground=self.colors['fg'],
                           focuscolor='none')
        self.style.map('TRadiobutton',
                      background=[('active', self.colors['bg'])])
        
        # Treeview styles
        self.style.configure('Treeview',
                           background=self.colors['entry_bg'],
                           foreground=self.colors['fg'],
                           fieldbackground=self.colors['entry_bg'],
                           borderwidth=1)
        self.style.configure('Treeview.Heading',
                           background=self.colors['frame_bg'],
                           foreground=self.colors['fg'],
                           borderwidth=1)
        self.style.map('Treeview',
                      background=[('selected', self.colors['accent'])],
                      foreground=[('selected', self.colors['fg'])])
        
        # Scrollbar styles
        self.style.configure('Vertical.TScrollbar',
                           background=self.colors['frame_bg'],
                           troughcolor=self.colors['bg'],
                           borderwidth=1,
                           arrowcolor=self.colors['fg'],
                           darkcolor=self.colors['frame_bg'],
                           lightcolor=self.colors['frame_bg'])
        
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Recording section
        record_frame = ttk.LabelFrame(main_frame, text="Recording", padding="10")
        record_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        
        # Recording mode selection
        mode_select_frame = ttk.Frame(record_frame)
        mode_select_frame.grid(row=0, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(0, 10))
        
        ttk.Label(mode_select_frame, text="Record:").grid(row=0, column=0, padx=(0, 5))
        self.record_mode_var = tk.StringVar(value="both")
        
        ttk.Radiobutton(mode_select_frame, text="Mouse Only", variable=self.record_mode_var, value="mouse", command=self.update_recording_mode).grid(row=0, column=1, padx=5)
        ttk.Radiobutton(mode_select_frame, text="Keyboard Only", variable=self.record_mode_var, value="keyboard", command=self.update_recording_mode).grid(row=0, column=2, padx=5)
        ttk.Radiobutton(mode_select_frame, text="Both", variable=self.record_mode_var, value="both", command=self.update_recording_mode).grid(row=0, column=3, padx=5)
        
        # Record button and status
        control_record_frame = ttk.Frame(record_frame)
        control_record_frame.grid(row=1, column=0, columnspan=3, sticky=(tk.W, tk.E), pady=(10, 0))
        
        self.record_btn = ttk.Button(control_record_frame, text="Start Recording", command=self.toggle_recording)
        self.record_btn.grid(row=0, column=0, padx=(0, 10))
        
        self.status_label = ttk.Label(control_record_frame, text="Ready to record")
        self.status_label.grid(row=0, column=1)
        
        # Events display
        events_frame = ttk.LabelFrame(main_frame, text="Recorded Events", padding="10")
        events_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        
        # Treeview for events
        self.events_tree = ttk.Treeview(events_frame, columns=("Time", "Type", "Details"), show="headings", height=8)
        self.events_tree.heading("Time", text="Time (s)")
        self.events_tree.heading("Type", text="Type")
        self.events_tree.heading("Details", text="Details")
        self.events_tree.column("Time", width=80)
        self.events_tree.column("Type", width=120)
        self.events_tree.column("Details", width=350)
        
        scrollbar = ttk.Scrollbar(events_frame, orient="vertical", command=self.events_tree.yview)
        self.events_tree.configure(yscrollcommand=scrollbar.set)
        
        self.events_tree.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        
        # Control buttons
        control_frame = ttk.Frame(main_frame)
        control_frame.grid(row=2, column=0, columnspan=2, pady=(0, 10))
        
        ttk.Button(control_frame, text="Clear Events", command=self.clear_events).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(control_frame, text="Save Recording", command=self.save_recording).grid(row=0, column=1, padx=5)
        ttk.Button(control_frame, text="Load Recording", command=self.load_recording).grid(row=0, column=2, padx=5)
        
        # Playback section
        playback_frame = ttk.LabelFrame(main_frame, text="Playback", padding="10")
        playback_frame.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E))
        
        self.play_btn = ttk.Button(playback_frame, text="Play Recording", command=self.toggle_playback)
        self.play_btn.grid(row=0, column=0, padx=(0, 10))
        
        ttk.Label(playback_frame, text="Speed:").grid(row=0, column=1, padx=(0, 5))
        self.speed_var = tk.DoubleVar(value=1.0)
        speed_spinbox = ttk.Spinbox(playback_frame, from_=0.1, to=5.0, increment=0.1, width=5, textvariable=self.speed_var)
        speed_spinbox.grid(row=0, column=2, padx=(0, 5))
        ttk.Label(playback_frame, text="x").grid(row=0, column=3, padx=(0, 10))
        
        # Playback mode selection
        self.mode_var = tk.StringVar(value="once")
        mode_frame = ttk.Frame(playback_frame)
        mode_frame.grid(row=0, column=4, padx=(10, 0))
        
        ttk.Radiobutton(mode_frame, text="Once", variable=self.mode_var, value="once", command=self.update_playback_mode).grid(row=0, column=0)
        ttk.Radiobutton(mode_frame, text="Cycle", variable=self.mode_var, value="cycle", command=self.update_playback_mode).grid(row=1, column=0)
        
        # Configure grid weights
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        events_frame.columnconfigure(0, weight=1)
        events_frame.rowconfigure(0, weight=1)
        
        # Key binding configuration
        keybind_frame = ttk.LabelFrame(main_frame, text="Key Bindings", padding="10")
        keybind_frame.grid(row=4, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Key binding entries
        ttk.Label(keybind_frame, text="Record Toggle:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.record_key_var = tk.StringVar(value=self.key_bindings['record_toggle'])
        self.record_key_entry = ttk.Entry(keybind_frame, textvariable=self.record_key_var, width=10)
        self.record_key_entry.grid(row=0, column=1, padx=(0, 10))
        
        ttk.Label(keybind_frame, text="Play Toggle:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.play_key_var = tk.StringVar(value=self.key_bindings['play_toggle'])
        self.play_key_entry = ttk.Entry(keybind_frame, textvariable=self.play_key_var, width=10)
        self.play_key_entry.grid(row=0, column=3, padx=(0, 10))
        
        ttk.Button(keybind_frame, text="Apply Keys", command=self.apply_keybindings).grid(row=0, column=4, padx=(10, 0))
        
        # Mode switching buttons
        mode_switch_frame = ttk.Frame(keybind_frame)
        mode_switch_frame.grid(row=1, column=0, columnspan=5, pady=(10, 0))
        
        ttk.Button(mode_switch_frame, text="Switch to Once Mode", command=lambda: self.set_mode('once')).grid(row=0, column=0, padx=(0, 5))
        ttk.Button(mode_switch_frame, text="Switch to Cycle Mode", command=lambda: self.set_mode('cycle')).grid(row=0, column=1, padx=5)
        self.current_mode_label = ttk.Label(mode_switch_frame, text="Current Mode: Once")
        # Create custom style for the mode label
        self.style.configure('Mode.TLabel', 
                           background=self.colors['bg'], 
                           foreground=self.colors['accent'])
        self.current_mode_label.configure(style='Mode.TLabel')
        self.current_mode_label.grid(row=0, column=2, padx=(10, 0))
        
        # Instructions
        instructions = """Instructions:
1. Choose recording mode: Mouse Only, Keyboard Only, or Both
2. Set custom key bindings above and click 'Apply Keys'
3. Use 'Switch to Once/Cycle Mode' buttons or radio buttons to change playback mode
4. Record your actions, then use your custom keys to play (respects current mode)
5. ESC always stops recording when active
6. Save/Load recordings as JSON files

Default Keys: F9=Record Toggle, F10=Play Toggle (start/stop, respects mode)
Supported keys: f1-f12, ctrl+letter, alt+letter, shift+letter, letter, space, etc."""
        
        # Instructions with custom styling
        instructions_label = ttk.Label(main_frame, text=instructions, justify=tk.LEFT, font=('TkDefaultFont', 8))
        self.style.configure('Instructions.TLabel',
                           background=self.colors['bg'],
                           foreground=self.colors['fg'],
                           font=('TkDefaultFont', 8))
        instructions_label.configure(style='Instructions.TLabel')
        instructions_label.grid(row=5, column=0, columnspan=2, pady=(10, 0))
    
    def setup_hotkeys(self):
        """Setup global hotkeys for recording control"""
        # Stop existing listener if running
        if self.hotkey_listener:
            self.hotkey_listener.stop()
            
        hotkeys = {
            f'<{self.key_bindings["record_toggle"]}>': self.hotkey_toggle_recording,
            f'<{self.key_bindings["play_toggle"]}>': self.hotkey_toggle_playback
        }
        
        try:
            self.hotkey_listener = GlobalHotKeys(hotkeys)
            self.hotkey_listener.start()
        except Exception as e:
            print(f"Warning: Could not setup global hotkeys: {e}")
    
    def update_recording_mode(self):
        """Update recording mode from radio buttons"""
        self.recording_mode = self.record_mode_var.get()
    
    def apply_keybindings(self):
        """Apply new key bindings from the input fields"""
        try:
            # Get new key bindings from input fields
            new_bindings = {
                'record_toggle': self.record_key_var.get().lower().strip(),
                'play_toggle': self.play_key_var.get().lower().strip()
            }
            
            # Validate keys are not empty
            for key, value in new_bindings.items():
                if not value:
                    messagebox.showerror("Error", f"Key binding for {key.replace('_', ' ').title()} cannot be empty!")
                    return
            
            # Update key bindings
            self.key_bindings = new_bindings
            
            # Restart hotkey listener with new bindings
            self.setup_hotkeys()
            
            messagebox.showinfo("Success", "Key bindings updated successfully!")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to apply key bindings: {str(e)}")
    
    def update_playback_mode(self):
        """Update playback mode from radio buttons"""
        self.playback_mode = self.mode_var.get()
        self.current_mode_label.config(text=f"Current Mode: {self.playback_mode.title()}")
    
    def set_mode(self, mode):
        """Set playback mode and update UI"""
        self.playback_mode = mode
        self.mode_var.set(mode)
        self.current_mode_label.config(text=f"Current Mode: {mode.title()}")
    
    def hotkey_toggle_recording(self):
        """Hotkey handler for F9 - toggle recording"""
        if not self.playing:  # Don't interfere with playback
            self.toggle_recording()
    
    def hotkey_toggle_playback(self):
        """Hotkey handler for play toggle - start/stop playback"""
        if not self.recording:  # Don't interfere with recording
            self.toggle_playback()
    
    def toggle_recording(self):
        if not self.recording:
            self.start_recording()
        else:
            self.stop_recording()
    
    def start_recording(self):
        self.recording = True
        self.events = []
        self.start_time = time.time()
        mode_text = self.recording_mode.replace('_', ' ').title()
        self.record_btn.config(text=f"Recording {mode_text}... (F9 or ESC to stop)")
        self.status_label.config(text=f"Recording {mode_text} (F9 or ESC to stop)")
        self.clear_events_display()
        
        # Start mouse listener if needed
        if self.recording_mode in ['mouse', 'both']:
            self.mouse_listener = MouseListener(
                on_move=self.on_mouse_move,
                on_click=self.on_mouse_click,
                on_scroll=self.on_mouse_scroll
            )
            self.mouse_listener.start()
        
        # Start keyboard listener (for ESC key and keyboard recording)
        self.keyboard_listener = KeyboardListener(
            on_press=self.on_key_press,
            on_release=self.on_key_release
        )
        self.keyboard_listener.start()
    
    def stop_recording(self):
        self.recording = False
        self.record_btn.config(text="Start Recording")
        self.status_label.config(text=f"Recorded {len(self.events)} events")
        
        if self.mouse_listener:
            self.mouse_listener.stop()
        if self.keyboard_listener:
            self.keyboard_listener.stop()
        
        self.update_events_display()
    
    def on_mouse_move(self, x, y):
        if self.recording and self.recording_mode in ['mouse', 'both']:
            event = {
                'type': 'mouse_move',
                'time': time.time() - self.start_time,
                'x': x,
                'y': y
            }
            self.events.append(event)
    
    def on_mouse_click(self, x, y, button, pressed):
        if self.recording and self.recording_mode in ['mouse', 'both']:
            event = {
                'type': 'mouse_click',
                'time': time.time() - self.start_time,
                'x': x,
                'y': y,
                'button': button.name,
                'pressed': pressed
            }
            self.events.append(event)
    
    def on_mouse_scroll(self, x, y, dx, dy):
        if self.recording and self.recording_mode in ['mouse', 'both']:
            event = {
                'type': 'mouse_scroll',
                'time': time.time() - self.start_time,
                'x': x,
                'y': y,
                'dx': dx,
                'dy': dy
            }
            self.events.append(event)
    
    def on_key_press(self, key):
        # Always check for ESC to stop recording
        if key == Key.esc and self.recording:
            self.stop_recording()
            return
        
        # Record keyboard events if in keyboard mode
        if self.recording and self.recording_mode in ['keyboard', 'both']:
            try:
                key_name = key.char if hasattr(key, 'char') and key.char else str(key).replace('Key.', '')
                event = {
                    'type': 'key_press',
                    'time': time.time() - self.start_time,
                    'key': key_name
                }
                self.events.append(event)
            except AttributeError:
                pass
    
    def on_key_release(self, key):
        # Record keyboard release events if in keyboard mode
        if self.recording and self.recording_mode in ['keyboard', 'both']:
            try:
                key_name = key.char if hasattr(key, 'char') and key.char else str(key).replace('Key.', '')
                event = {
                    'type': 'key_release',
                    'time': time.time() - self.start_time,
                    'key': key_name
                }
                self.events.append(event)
            except AttributeError:
                pass
    
    def clear_events(self):
        self.events = []
        self.clear_events_display()
        self.status_label.config(text="Events cleared")
    
    def clear_events_display(self):
        for item in self.events_tree.get_children():
            self.events_tree.delete(item)
    
    def update_events_display(self):
        self.clear_events_display()
        for event in self.events:
            time_str = f"{event['time']:.2f}"
            event_type = event['type']
            
            if event_type == 'mouse_move':
                details = f"Move to ({event['x']}, {event['y']})"
            elif event_type == 'mouse_click':
                action = "Press" if event['pressed'] else "Release"
                details = f"{action} {event['button']} at ({event['x']}, {event['y']})"
            elif event_type == 'mouse_scroll':
                details = f"Scroll ({event['dx']}, {event['dy']}) at ({event['x']}, {event['y']})"
            elif event_type == 'key_press':
                details = f"Press '{event['key']}'"
            elif event_type == 'key_release':
                details = f"Release '{event['key']}'"
            else:
                details = str(event)
            
            display_type = event_type.replace('_', ' ').title()
            self.events_tree.insert("", "end", values=(time_str, display_type, details))
    
    def save_recording(self):
        if not self.events:
            messagebox.showwarning("No Data", "No events to save!")
            return
        
        filename = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Save Mouse Recording"
        )
        
        if filename:
            try:
                data = {
                    'events': self.events,
                    'created': datetime.now().isoformat(),
                    'total_events': len(self.events),
                    'duration': self.events[-1]['time'] if self.events else 0
                }
                
                with open(filename, 'w') as f:
                    json.dump(data, f, indent=2)
                
                messagebox.showinfo("Success", f"Recording saved to {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to save recording: {str(e)}")
    
    def load_recording(self):
        filename = filedialog.askopenfilename(
            filetypes=[("JSON files", "*.json"), ("All files", "*.*")],
            title="Load Mouse Recording"
        )
        
        if filename:
            try:
                with open(filename, 'r') as f:
                    data = json.load(f)
                
                self.events = data['events']
                self.update_events_display()
                self.status_label.config(text=f"Loaded {len(self.events)} events")
                messagebox.showinfo("Success", f"Recording loaded from {filename}")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load recording: {str(e)}")
    
    def toggle_playback(self):
        """Toggle playback - start if stopped, stop if playing"""
        if self.playing:
            # Stop playback
            self.stop_playback()
        else:
            # Start playback
            if not self.events:
                messagebox.showwarning("No Data", "No events to play!")
                return
            
            # Start playback in a separate thread
            playback_thread = threading.Thread(target=self._play_events)
            playback_thread.daemon = True
            playback_thread.start()
    
    def stop_playback(self):
        """Stop the current playback"""
        if self.playing:
            self.playing = False
            self.play_btn.config(text="Play Recording")
            self.status_label.config(text="Playback stopped")
    
    def _play_events(self):
        self.playing = True
        self.play_btn.config(text="Stop Playback")
        
        cycle_mode = (self.playback_mode == 'cycle')
        cycle_count = 0
        
        try:
            mouse_controller = mouse.Controller()
            keyboard_controller = keyboard.Controller()
            speed_factor = self.speed_var.get()
            
            # Main playback loop - cycles if cycle_mode is True
            while self.playing:
                cycle_count += 1
                if cycle_mode:
                    self.status_label.config(text=f"Playing cycle {cycle_count}... (F10 to stop)")
                else:
                    self.status_label.config(text="Playing...")
                
                last_time = 0
                for event in self.events:
                    if not self.playing:  # Allow stopping playback
                        break
                    
                    # Wait for the appropriate time
                    wait_time = (event['time'] - last_time) / speed_factor
                    if wait_time > 0:
                        time.sleep(wait_time)
                    
                    # Execute the event
                    event_type = event['type']
                    
                    if event_type == 'mouse_move':
                        mouse_controller.position = (event['x'], event['y'])
                    elif event_type == 'mouse_click':
                        mouse_controller.position = (event['x'], event['y'])
                        button_map = {'left': Button.left, 'right': Button.right, 'middle': Button.middle}
                        button = button_map.get(event['button'], Button.left)
                        
                        if event['pressed']:
                            mouse_controller.press(button)
                        else:
                            mouse_controller.release(button)
                    elif event_type == 'mouse_scroll':
                        mouse_controller.position = (event['x'], event['y'])
                        mouse_controller.scroll(event['dx'], event['dy'])
                    elif event_type == 'key_press':
                        # Simulate key press
                        self._simulate_key_press(keyboard_controller, event['key'])
                    elif event_type == 'key_release':
                        # Simulate key release
                        self._simulate_key_release(keyboard_controller, event['key'])
                    
                    last_time = event['time']
                
                # If not cycling, break after one playthrough
                if not cycle_mode:
                    break
                    
                # Small pause between cycles to prevent overwhelming the system
                if cycle_mode and self.playing:
                    time.sleep(0.1)
        
        except Exception as e:
            messagebox.showerror("Playback Error", f"Error during playback: {str(e)}")
        
        finally:
            self.playing = False
            self.play_btn.config(text="Play Recording")
            if cycle_mode and cycle_count > 1:
                self.status_label.config(text=f"Completed {cycle_count} cycles")
            else:
                self.status_label.config(text="Playback completed")
    
    def _simulate_key_press(self, keyboard_controller, key_name):
        """Simulate a key press event"""
        try:
            # Handle special keys
            if key_name in ['space', 'enter', 'tab', 'shift', 'ctrl', 'alt', 'cmd', 'backspace', 'delete']:
                special_keys = {
                    'space': Key.space,
                    'enter': Key.enter,
                    'tab': Key.tab,
                    'shift': Key.shift,
                    'ctrl': Key.ctrl,
                    'alt': Key.alt,
                    'cmd': Key.cmd,
                    'backspace': Key.backspace,
                    'delete': Key.delete
                }
                keyboard_controller.press(special_keys[key_name])
            elif len(key_name) == 1:
                # Regular character
                keyboard_controller.press(key_name)
        except Exception as e:
            print(f"Error simulating key press '{key_name}': {e}")
    
    def _simulate_key_release(self, keyboard_controller, key_name):
        """Simulate a key release event"""
        try:
            # Handle special keys
            if key_name in ['space', 'enter', 'tab', 'shift', 'ctrl', 'alt', 'cmd', 'backspace', 'delete']:
                special_keys = {
                    'space': Key.space,
                    'enter': Key.enter,
                    'tab': Key.tab,
                    'shift': Key.shift,
                    'ctrl': Key.ctrl,
                    'alt': Key.alt,
                    'cmd': Key.cmd,
                    'backspace': Key.backspace,
                    'delete': Key.delete
                }
                keyboard_controller.release(special_keys[key_name])
            elif len(key_name) == 1:
                # Regular character
                keyboard_controller.release(key_name)
        except Exception as e:
            print(f"Error simulating key release '{key_name}': {e}")
    
    def run(self):
        try:
            self.root.mainloop()
        finally:
            # Clean up hotkey listener
            if self.hotkey_listener:
                self.hotkey_listener.stop()


if __name__ == "__main__":
    # Check if required libraries are installed
    try:
        import pynput
    except ImportError:
        print("pynput library is required. Install it using: pip install pynput")
        exit(1)
    
    app = MouseRecorder()
    app.run()
