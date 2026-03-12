# IMPORTANT
# Remember to activate the virtual environment before you run the program or it wont work
import cv2
import mediapipe as mp
import time

# This variable detects our hands
mp_hands = mp.solutions.hands

# Draws line on our hands
mp_draw = mp.solutions.drawing_utils

# Activates our camera
capture = cv2.VideoCapture(0)
capture.set(3, 1280)
capture.set(4, 720)

def main():
    while True:

        # The camera will try to work only once, the shutdown if it doesnt work the first Time
        # we have the success variable so that we can try to get it to work a couple time before shutting down
        attempt = 0
        success, img = capture.read()
        while not success and attempt < 5:
            time.sleep(0.2)
            success, img = capture.read()
            attempt += 1
        if not success:
            print("Failed to read frame")
            break

        # Un-inverses the camera
        img = cv2.filp(img, 1)

        # Creates the window
        cv2.imshow("chud detector", img)

        if cv2.waitKey(1) &0xFF == ord('q'):
            break

    capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
