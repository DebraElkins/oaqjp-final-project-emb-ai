import requests  # Import the requests library to handle HTTP requests


# define a function to detect emotion in provided text
# the function calls Watson NLP library
def emotion_detector(text_to_analyze):

    # URL of the Watson NLP emotion detection service
    url = 'https://sn-watson-emotion.labs.skills.network/v1/watson.runtime.nlp.v1/NlpService/EmotionPredict'

    # set the Headers for the API request
    my_headers = {"grpc-metadata-mm-model-id": "emotion_aggregated-workflow_lang_en_stock"}

    # create an input dictionary with the text to be analyzed
    input_json = { "raw_document": { "text": text_to_analyze } }

    # Send a POST request to the API with the text and headers
    response = requests.post(url, json = input_json, headers=my_headers) 

    # Return a the response text with emotion detection results
    return response.text