import requests  # Import the requests library to handle HTTP requests
import json  # Import json library to handle JSON objects

# define a function to detect emotion in provided text
# the function calls Watson NLP library
def emotion_detector(text_to_analyze):

    #check upfront if no text was submitted for analysis
    # if no text, do not call emotion_detector, return error 400, "Invalid text! Please try again!"
    if not text_to_analyze:
        return "Invalid text! Please try again!", 400

    # URL of the Watson NLP emotion detection service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'

    # set the Headers for the API request
    my_headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    # create an input dictionary with the text to be analyzed
    input_json = { "raw_document": { "text": text_to_analyze } }

    # Send a POST request to the API with the text and headers
    response = requests.post(url, json = input_json, headers=my_headers) 

    # HANDLE DIFFERENT RESPONSE STATUS CODES
    # If the response status code is 200-OK, parse the response
    if response.status_code == 200:
        # parse the response into JSON
        formatted_response = json.loads(response.text)
        # Extract the emotion scores from the response
        scores = formatted_response['emotionPredictions'][0]['emotion']
        anger_score = scores['anger']
        disgust_score = scores['disgust']
        fear_score = scores['fear']
        joy_score = scores['joy']
        sadness_score = scores['sadness']
        # create the output formatted dictionary
        emotion_scores = {
            'anger': anger_score,
            'disgust': disgust_score,
            'fear': fear_score,
            'joy': joy_score,
            'sadness': sadness_score
        }
        # find the dominant emotion with the highest score
        # then add it to the emotion_scores dictionary
        dominant_emotion_score = max(emotion_scores, key=emotion_scores.get)
        emotion_scores['dominant_emotion'] = dominant_emotion_score

    # If the response status code is 400, display a response with values for all keys being None
    elif response.status_code == 400:
         # create the output formatted dictionary
        emotion_scores = {
            'anger': None,
            'disgust': None,
            'fear': None,
            'joy': None,
            'sadness': None,
            'dominant_emotion':None
        }

    # Return the emotion detection results as a dictionary
    return emotion_scores

