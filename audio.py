import ctypes
ctypes.windll.winmm.mciSendStringW("open new Type waveaudio Alias recsound", "", 0, 0)
ctypes.windll.winmm.mciSendStringW("record recsound", "", 0, 0)
input()
import os
ctypes.windll.winmm.mciSendStringW(f"save recsound {os.getcwd()}\\record.wav", "", 0, 0)
ctypes.windll.winmm.mciSendStringW("close recsound ", "", 0, 0)
