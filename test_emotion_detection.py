#load package to test emotion_detection.py
from EmotionDetection.emotion_detection import emotion_detector
import unittest  # Unit Test package

#define class for testing emotions
class TestEomtionDetection(unittest.TestCase):
    def test_emotion_detector(self):

        #test case for joy
        result_1 = emotion_detector('I am glad this happened')
        self.assertEqual(result_1['dominant_emotion'], 'joy')

        #test case for anger
        result_2 = emotion_detector('I am really mad about this')
        self.assertEqual(result_2['dominant_emotion'], 'anger')

        #test case for disgust
        result_3 = emotion_detector('I feel disgusted just hearing about this')
        self.assertEqual(result_3['dominant_emotion'], 'disgust')

        #test case for sadness
        result_4 = emotion_detector('I am so sad about this')
        self.assertEqual(result_4['dominant_emotion'], 'sadness')

        #test case for fear
        result_5 = emotion_detector('I am really afraid that this will happen')
        self.assertEqual(result_5['dominant_emotion'], 'fear')


# setup test to run when called
# test with >python3.11 test_sentiment_analysis.py
unittest.main()