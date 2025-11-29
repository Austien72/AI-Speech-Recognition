import pyglet
import speech_recognition as sr
from Play_wav import play_audio

r = sr.Recognizer()


def initspeech():
    print('Listening....')
    file1 = pyglet.resource.media('definite.mp3')
    file2 = pyglet.resource.media('job-done.mp3')

    file1.play()
    pyglet.app.run()
    '''with sr.Microphone() as source:
        print('Say Something')
        audio = r.listen(source)'''

    file2.play()
    pyglet.app.run()
    command = " "
    try:
        '''command = r.recognize_google(audio)'''
    except:
        print("Couldn't understand you")
    print(command)

play_audio('job-done.wav')
