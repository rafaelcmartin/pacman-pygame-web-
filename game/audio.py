
# audio.py
import pygame

class Audio:
    def __init__(self):
        pygame.mixer.init(frequency=22050, size=-16, channels=2, buffer=256)
        self.sounds = {}

    def load_basic(self):
        # generate simple beep sounds procedurally if no files present
        # We'll create a short tone in memory using pygame.sndarray if available.
        try:
            import numpy as np
            def tone(freq=800, ms=60, vol=0.25):
                rate=22050
                n=int(rate*ms/1000)
                t=np.arange(n)/rate
                wave=(np.sin(2*np.pi*freq*t)*32767*vol).astype('int16')
                stereo=np.repeat(wave[:,None], 2, axis=1)
                return pygame.sndarray.make_sound(stereo)
            self.sounds['dot']=tone(900,40,0.15)
            self.sounds['power']=tone(400,120,0.25)
            self.sounds['eat']=tone(1200,120,0.3)
            self.sounds['death']=tone(200,400,0.3)
            self.sounds['start']=tone(600,500,0.2)
        except Exception:
            # fallback: no-op sounds
            class Silent: 
                def play(self): pass
            self.sounds = {k:Silent() for k in ('dot','power','eat','death','start')}

    def play(self, name):
        s = self.sounds.get(name)
        if s: s.play()
