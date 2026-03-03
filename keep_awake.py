import ctypes
import time

# Windows execution state constants (from official docs)
ES_CONTINUOUS = 0x80000000
ES_SYSTEM_REQUIRED = 0x00000001
ES_DISPLAY_REQUIRED = 0x00000002


def set_execution_state(flags):
    result = ctypes.windll.kernel32.SetThreadExecutionState(flags)
    return result != 0


def prevent_sleep(duration_seconds=None):
    print("Preventing Windows sleep and display timeout...")
    print("Press Ctrl+C to stop and restore normal behavior.")

    active_flags = ES_CONTINUOUS | ES_SYSTEM_REQUIRED | ES_DISPLAY_REQUIRED

    success = set_execution_state(active_flags)
    if not success:
        print("Warning: Failed to set execution state (limited effect possible).")

    try:
        if duration_seconds is not None and duration_seconds > 0:
            print(f"Keeping awake for {duration_seconds} seconds...")
            time.sleep(duration_seconds)
        else:
            print("Keeping awake indefinitely. Use Ctrl+C to exit.")
            while True:
                time.sleep(1800)  # 30 minutes → extremely low CPU usage
    except KeyboardInterrupt:
        print("\nInterrupted by user.")
    finally:
        # Always restore normal behavior (critical best practice)
        print("Restoring normal sleep settings...")
        set_execution_state(ES_CONTINUOUS)
        print("Done. Computer can now sleep normally.")


if __name__ == "__main__":
    # prevent_sleep(3600)      # 1 hour
    prevent_sleep()  # forever until Ctrl+C
