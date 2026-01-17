import cv2
import math
import os
import time
import pickle

__location__ = os.path.realpath(
    os.path.join(os.getcwd(), os.path.dirname(__file__)))

def grayScaleAscii(gray):
    map = " .'^\",:;Ii!i<>~+_-?][}{1)(|\ /tfjrxnuvczXYUJC LQ0OZwmpqdbkhao*#MW&8%B@$ "
    return map[math.floor((gray/255)*70)]

def convertImageToDisplay(img): #w and h are the dimensions of the terminal in measured characters
    display = ""

    w, h = os.get_terminal_size()
    
    imgHeight, imgWidth, _ = img.shape

    aspectRatio = imgWidth / imgHeight

    newSizeW = math.floor(h*aspectRatio)
    newSizeH = h

    newSizeW = newSizeW * 2

    img = cv2.resize(img, (newSizeW, newSizeH))

    img_gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    
    imgOffset = math.floor(w/2 - newSizeW/2)

    chars = []

    for y in range(h):
        for x in range(w):
            if x - imgOffset < newSizeW and y < newSizeH and x - imgOffset > -1:
                b, g, r = img[y, x - imgOffset]
                #display = display + grayScaleAscii(grayImg[y,x - imgOffset][0])
                #chars.append(grayScaleAscii(grayImg[y,x - imgOffset][0]))
                chars.append(grayScaleAscii(img_gray[y,x - imgOffset]))
            else:
                #display = display + " "
                chars.append(" ")
        if y < h-1:
            #display = display + "\n"
            chars.append("\n")
    display = "".join(chars)

    """cv2.imshow("Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()"""

    return display

def playVideo(video):
    cap = cv2.VideoCapture(__location__ + "/media/" + video + ".mp4")

    with open(__location__ + "/media/cache.pkl", 'rb') as inp:
        cache = pickle.load(inp)

    timer = 0
    fps = cap.get(cv2.CAP_PROP_FPS)
    total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

    frames = []
    counter = 0

    inCache = False
    for c in cache:
        if not(useCache):
            break
        if c[0] == video:
            frames = c[1]
            inCache = True
            print(c[2])
            break

    while True and not(inCache):

        """waitTime = 1/fps - (time.time() - timer)
        if waitTime > 0:
            time.sleep(waitTime)
        timer = time.time()"""

        if preLoad:
            print(str(round(100*counter/total_frames,2)) + "%")
            counter = counter + 1

        ret, frame = cap.read()
        
        if not ret:
            break  # End of video

        if preLoad:
            frames.append(convertImageToDisplay(frame))
        else:
            cv2.imshow("Video", frame)
            print(convertImageToDisplay(frame))
        

        if cv2.waitKey(1) == 27:   # ESC to quit
            break
    
    if not(inCache) and useCache:
        cache.append([video, frames, os.get_terminal_size()])
        with open("cache.pkl", 'wb') as outp:
            pickle.dump(cache, outp, pickle.HIGHEST_PROTOCOL)
        os.rename(__location__ + "/cache.pkl", __location__ + "/media/cache.pkl")
    
    if preLoad:
        print("Press enter to play")
        d = input()

        for f in frames:
            waitTime = 1/fps - (time.time() - timer)
            if waitTime > 0:
                time.sleep(waitTime)
            timer = time.time()
            print(f)
            

    cap.release()
    
def videoLength(video):
    cap = cv2.VideoCapture(__location__ + "/media/" + video + ".mp4")

    # Duration in seconds
    duration = cap.get(cv2.CAP_PROP_FRAME_COUNT) / cap.get(cv2.CAP_PROP_FPS)

    cap.release()

    return duration

def rgb_to_ansi_fg(r, g, b):
    return f"\033[38;2;{r};{g};{b}m"

def emptyCache():
    cache = []
    with open("cache.pkl", 'wb') as outp:
        pickle.dump(cache, outp, pickle.HIGHEST_PROTOCOL)
    os.rename(__location__ + "/cache.pkl", __location__ + "/media/cache.pkl")

#print(convertImageToDisplay(cv2.imread(__location__ + "/media/bird.jpg")))

"""class bcolors:
    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    ENDC = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'
print(bcolors.WARNING + "Warning: No active frommets remain. Continue?" + bcolors.ENDC)"""
#colored text in terminal

useCache = False
preLoad = False

while True:
    dir_list = os.listdir(__location__ + "/media/")
    print("enter video name (press enter to exit):")
    fileList = []
    for k in dir_list:
        if k[-4:] == ".mp4":
            fileList.append("- " + k[:-4] + " (" + str(round(videoLength(k[:-4]))) + "s)")
    fileList.sort()
    for f in fileList:
        print(f)
    name = input()
    if name == "":
        break
    if name == "deleteCache":
        emptyCache()
        continue
    if name == "useCache":
        if useCache:
            useCache = False
            print("disabled cache")
        else:
            useCache = True
            print("enabled cache")
        continue
    if name == "preLoad":
        if preLoad:
            preLoad = False
            useCache = False
            print("preload disabled")
        else:
            preLoad = True
            print("preload enabled")
        continue
    playVideo(name)
    print("end of video")
    print("-----------------------------")