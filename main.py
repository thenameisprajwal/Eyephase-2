# import cv2
# import mediapipe as mp
# import pyautogui
# import numpy as np
# import time

# pyautogui.FAILSAFE = False
# pyautogui.PAUSE = 0

# # =====================
# # SETTINGS
# # =====================

# SMOOTHING = 7
# FRAME_MARGIN = 100

# screen_w, screen_h = pyautogui.size()

# hover_mode = False

# eye_timer = None
# mouth_timer = None

# prev_x, prev_y = 0,0

# # =====================
# # MEDIAPIPE
# # =====================

# mp_hands = mp.solutions.hands
# mp_face = mp.solutions.face_mesh

# hands = mp_hands.Hands(
#     max_num_hands=1,
#     min_detection_confidence=0.7,
#     min_tracking_confidence=0.7
# )

# face_mesh = mp_face.FaceMesh(
#     max_num_faces=1,
#     refine_landmarks=True
# )

# # =====================
# # CAMERA
# # =====================

# cam = cv2.VideoCapture(0)

# # 👉 Added for stability (IMPORTANT)
# cam.set(cv2.CAP_PROP_BRIGHTNESS, 150)
# cam.set(cv2.CAP_PROP_CONTRAST, 50)

# while True:

#     success, frame = cam.read()
#     if not success:
#         break

#     frame = cv2.flip(frame,1)

#     h,w,_ = frame.shape

#     rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

#     hand_results = hands.process(rgb)
#     face_results = face_mesh.process(rgb)

# # =====================
# # HAND CURSOR CONTROL
# # =====================

#     if hover_mode and hand_results.multi_hand_landmarks:

#         hand = hand_results.multi_hand_landmarks[0]

#         index = hand.landmark[8]

#         x = int(index.x * w)
#         y = int(index.y * h)

#         screen_x = np.interp(x,(FRAME_MARGIN,w-FRAME_MARGIN),(0,screen_w))
#         screen_y = np.interp(y,(FRAME_MARGIN,h-FRAME_MARGIN),(0,screen_h))

#         curr_x = prev_x + (screen_x-prev_x)/SMOOTHING
#         curr_y = prev_y + (screen_y-prev_y)/SMOOTHING

#         pyautogui.moveTo(curr_x,curr_y)

#         prev_x,prev_y = curr_x,curr_y

# # =====================
# # FACE GESTURES
# # =====================

#     if face_results.multi_face_landmarks:

#         face = face_results.multi_face_landmarks[0]

#         left_eye = abs(face.landmark[159].y - face.landmark[145].y)
#         right_eye = abs(face.landmark[386].y - face.landmark[374].y)

#         mouth = abs(face.landmark[13].y - face.landmark[14].y)

# # =====================
# # HOVER TOGGLE (EYES)
# # =====================

#         # 👉 FIXED threshold (0.015 instead of 0.01)
#         if left_eye < 0.015 and right_eye < 0.015:

#             if eye_timer is None:
#                 eye_timer = time.time()

#             elif time.time() - eye_timer > 5:

#                 hover_mode = not hover_mode
#                 print("Hover Mode:",hover_mode)

#                 eye_timer = None
#                 # ❌ removed sleep (was breaking detection)

#         else:
#             eye_timer = None

# # =====================
# # MOUTH CLICK
# # =====================

#         if mouth > 0.03:

#             if mouth_timer is None:
#                 mouth_timer = time.time()

#         else:

#             if mouth_timer:

#                 duration = time.time() - mouth_timer

#                 if 0.5 < duration < 2:
#                     pyautogui.click()

#                 elif duration > 3:
#                     pyautogui.doubleClick()

#                 mouth_timer = None

# # =====================
# # HAND GESTURES
# # =====================

#     if hover_mode and hand_results.multi_hand_landmarks:

#         hand = hand_results.multi_hand_landmarks[0]

#         # -------- RIGHT CLICK (TWO FINGERS) --------
#         index_tip = hand.landmark[8]
#         middle_tip = hand.landmark[12]

#         index_pip = hand.landmark[6]
#         middle_pip = hand.landmark[10]

#         if index_tip.y < index_pip.y and middle_tip.y < middle_pip.y:
#             pyautogui.rightClick()
#             time.sleep(0.6)

#         # -------- LEFT HAND THUMBS UP = DOUBLE CLICK --------
#         thumb_tip = hand.landmark[4]
#         thumb_ip = hand.landmark[3]

#         index_tip = hand.landmark[8]
#         middle_tip = hand.landmark[12]
#         ring_tip = hand.landmark[16]
#         pinky_tip = hand.landmark[20]

#         index_pip = hand.landmark[6]
#         middle_pip = hand.landmark[10]
#         ring_pip = hand.landmark[14]
#         pinky_pip = hand.landmark[18]

#         if (thumb_tip.y < thumb_ip.y and
#             index_tip.y > index_pip.y and
#             middle_tip.y > middle_pip.y and
#             ring_tip.y > ring_pip.y and
#             pinky_tip.y > pinky_pip.y):

#             pyautogui.doubleClick()
#             time.sleep(0.8)

# # =====================

#     cv2.imshow("EyeOS Mouse Control",frame)

#     if cv2.waitKey(1) & 0xFF == 27:
#         break

# cam.release()
# cv2.destroyAllWindows()

# import cv2
# import mediapipe as mp
# import pyautogui
# import numpy as np
# import time

# pyautogui.FAILSAFE = False
# pyautogui.PAUSE = 0

# # =====================
# # SETTINGS
# # =====================

# SMOOTHING = 7
# FRAME_MARGIN = 100

# screen_w, screen_h = pyautogui.size()

# hover_mode = False

# palm_timer = None
# mouth_timer = None

# prev_x, prev_y = 0,0

# # =====================
# # MEDIAPIPE
# # =====================

# mp_hands = mp.solutions.hands
# mp_face = mp.solutions.face_mesh

# hands = mp_hands.Hands(
#     max_num_hands=1,
#     min_detection_confidence=0.7,
#     min_tracking_confidence=0.7
# )

# face_mesh = mp_face.FaceMesh(
#     max_num_faces=1,
#     refine_landmarks=True
# )

# # =====================
# # CAMERA
# # =====================

# cam = cv2.VideoCapture(0)

# cam.set(cv2.CAP_PROP_BRIGHTNESS, 150)
# cam.set(cv2.CAP_PROP_CONTRAST, 50)

# while True:

#     success, frame = cam.read()
#     if not success:
#         break

#     frame = cv2.flip(frame,1)
#     h,w,_ = frame.shape

#     rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

#     hand_results = hands.process(rgb)
#     face_results = face_mesh.process(rgb)

# # =====================
# # HAND CURSOR CONTROL
# # =====================

#     if hover_mode and hand_results.multi_hand_landmarks:

#         hand = hand_results.multi_hand_landmarks[0]
#         index = hand.landmark[8]

#         x = int(index.x * w)
#         y = int(index.y * h)

#         screen_x = np.interp(x,(FRAME_MARGIN,w-FRAME_MARGIN),(0,screen_w))
#         screen_y = np.interp(y,(FRAME_MARGIN,h-FRAME_MARGIN),(0,screen_h))

#         curr_x = prev_x + (screen_x-prev_x)/SMOOTHING
#         curr_y = prev_y + (screen_y-prev_y)/SMOOTHING

#         pyautogui.moveTo(curr_x,curr_y)

#         prev_x,prev_y = curr_x,curr_y

# # =====================
# # FACE GESTURES (UNCHANGED)
# # =====================

#     if face_results.multi_face_landmarks:

#         face = face_results.multi_face_landmarks[0]

#         mouth = abs(face.landmark[13].y - face.landmark[14].y)

# # =====================
# # MOUTH CLICK
# # =====================

#         if mouth > 0.03:

#             if mouth_timer is None:
#                 mouth_timer = time.time()

#         else:

#             if mouth_timer:

#                 duration = time.time() - mouth_timer

#                 if 0.5 < duration < 2:
#                     pyautogui.click()

#                 elif duration > 3:
#                     pyautogui.doubleClick()

#                 mouth_timer = None

# # =====================
# # HAND GESTURES
# # =====================

#     if hand_results.multi_hand_landmarks:

#         hand = hand_results.multi_hand_landmarks[0]

#         # Landmarks
#         thumb_tip = hand.landmark[4]
#         thumb_ip = hand.landmark[3]

#         index_tip = hand.landmark[8]
#         middle_tip = hand.landmark[12]
#         ring_tip = hand.landmark[16]
#         pinky_tip = hand.landmark[20]

#         index_pip = hand.landmark[6]
#         middle_pip = hand.landmark[10]
#         ring_pip = hand.landmark[14]
#         pinky_pip = hand.landmark[18]

#         # =====================
#         # ✋ OPEN PALM → HOVER TOGGLE
#         # =====================

#         if (thumb_tip.y < thumb_ip.y and
#             index_tip.y < index_pip.y and
#             middle_tip.y < middle_pip.y and
#             ring_tip.y < ring_pip.y and
#             pinky_tip.y < pinky_pip.y):

#             if palm_timer is None:
#                 palm_timer = time.time()

#             elif time.time() - palm_timer > 2:   # fast toggle (2 sec)
#                 hover_mode = not hover_mode
#                 print("Hover Mode:", hover_mode)
#                 palm_timer = None

#         else:
#             palm_timer = None

#         # =====================
#         # RIGHT CLICK (UNCHANGED)
#         # =====================

#         if hover_mode:
#             if index_tip.y < index_pip.y and middle_tip.y < middle_pip.y:
#                 pyautogui.rightClick()
#                 time.sleep(0.6)

#         # =====================
#         # THUMBS UP → DOUBLE CLICK (UNCHANGED)
#         # =====================

#         if hover_mode:
#             if (thumb_tip.y < thumb_ip.y and
#                 index_tip.y > index_pip.y and
#                 middle_tip.y > middle_pip.y and
#                 ring_tip.y > ring_pip.y and
#                 pinky_tip.y > pinky_pip.y):

#                 pyautogui.doubleClick()
#                 time.sleep(0.8)

# # =====================

#     cv2.imshow("EyeOS Mouse Control",frame)

#     if cv2.waitKey(1) & 0xFF == 27:
#         break

# cam.release()
# cv2.destroyAllWindows()









import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import time

pyautogui.FAILSAFE = False
pyautogui.PAUSE = 0

# =====================
# SETTINGS
# =====================

SMOOTHING = 7
FRAME_MARGIN = 100

screen_w, screen_h = pyautogui.size()

hover_mode = False
palm_timer = None

prev_x, prev_y = 0,0

# =====================
# MEDIAPIPE
# =====================

mp_hands = mp.solutions.hands

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

# =====================
# CAMERA
# =====================

cam = cv2.VideoCapture(0)

cam.set(cv2.CAP_PROP_BRIGHTNESS, 150)
cam.set(cv2.CAP_PROP_CONTRAST, 50)

while True:

    success, frame = cam.read()
    if not success:
        break

    frame = cv2.flip(frame,1)
    h,w,_ = frame.shape

    rgb = cv2.cvtColor(frame,cv2.COLOR_BGR2RGB)

    hand_results = hands.process(rgb)

# =====================
# HAND DETECTION
# =====================

    if hand_results.multi_hand_landmarks:

        hand = hand_results.multi_hand_landmarks[0]

        # Detect LEFT hand
        is_left = False
        if hand_results.multi_handedness:
            label = hand_results.multi_handedness[0].classification[0].label
            if label == "Left":
                is_left = True

        # Landmarks
        thumb_tip = hand.landmark[4]
        thumb_ip = hand.landmark[3]

        index_tip = hand.landmark[8]
        middle_tip = hand.landmark[12]
        ring_tip = hand.landmark[16]
        pinky_tip = hand.landmark[20]

        index_pip = hand.landmark[6]
        middle_pip = hand.landmark[10]
        ring_pip = hand.landmark[14]
        pinky_pip = hand.landmark[18]

        # =====================
        # ✋ OPEN PALM → HOVER TOGGLE (LEFT HAND)
        # =====================
        if is_left:
            if (thumb_tip.y < thumb_ip.y and
                index_tip.y < index_pip.y and
                middle_tip.y < middle_pip.y and
                ring_tip.y < ring_pip.y and
                pinky_tip.y < pinky_pip.y):

                if palm_timer is None:
                    palm_timer = time.time()

                elif time.time() - palm_timer > 2:
                    hover_mode = not hover_mode
                    print("Hover Mode:", hover_mode)
                    palm_timer = None

            else:
                palm_timer = None

# =====================
# CURSOR CONTROL
# =====================

        if hover_mode:

            x = int(index_tip.x * w)
            y = int(index_tip.y * h)

            screen_x = np.interp(x,(FRAME_MARGIN,w-FRAME_MARGIN),(0,screen_w))
            screen_y = np.interp(y,(FRAME_MARGIN,h-FRAME_MARGIN),(0,screen_h))

            curr_x = prev_x + (screen_x-prev_x)/SMOOTHING
            curr_y = prev_y + (screen_y-prev_y)/SMOOTHING

            pyautogui.moveTo(curr_x,curr_y)

            prev_x,prev_y = curr_x,curr_y

# =====================
# HAND GESTURES
# =====================

        if hover_mode and is_left:

            # ✌️ PEACE SIGN → RIGHT CLICK
            if (index_tip.y < index_pip.y and
                middle_tip.y < middle_pip.y and
                ring_tip.y > ring_pip.y and
                pinky_tip.y > pinky_pip.y):

                pyautogui.rightClick()
                time.sleep(0.6)

            # 👍 THUMBS UP → DOUBLE CLICK
            if (thumb_tip.y < thumb_ip.y and
                index_tip.y > index_pip.y and
                middle_tip.y > middle_pip.y and
                ring_tip.y > ring_pip.y and
                pinky_tip.y > pinky_pip.y):

                pyautogui.doubleClick()
                time.sleep(0.8)

# =====================

    cv2.imshow("EyeOS Mouse Control",frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

cam.release()
cv2.destroyAllWindows()