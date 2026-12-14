''' Executing this function initiates the application of emotion
    detection to be executed over the Flask channel and deployed on
    localhost:5000.
'''
# Import Flask, render_template, request from the flask pramework package : 
from flask import Flask, jsonify, render_template, request
# Import the sentiment_analyzer function from the package created: 
from EmotionDetection.emotion_detection import emotion_detector

##############################

#Initiate the flask app
# create an instance of a Flask app called "Emotion Detector"
app = Flask("Emotion Detector")

##############################

# Define the route "/emotionDetector" to get input text
#then calls emotion_detector function and returns a formatted result
@app.route("/emotionDetector")
def sent_analyzer():
    ''' This code receives the text from the HTML interface and 
        runs emotion detection over it using emotion_detector()
        function. 
        Returns JSON object format {"name of emotion": score, ..., "dominant_emotion":"emotionName" }
    '''
    # Retrieve the text to analyze from the request arguments
    text_to_analyze = request.args.get('textToAnalyze')
    # Pass the text to the sentiment_analyzer function and store the response
    response = emotion_detector(text_to_analyze)

    # Return the emotion scores as a JSON response
    return jsonify(response)


##############################
# define the route "/" and run the render_template function on index.html template
@app.route("/")
def render_index_page():
    ''' This function initiates the rendering of the main application
        page over the Flask channel
    '''
    return render_template('index.html')


##############################
# setup Flask web server on localhost port 5000
if __name__ == "__main__":
    ''' This functions executes the flask app and deploys it on localhost:5000
    '''
    app.run(host="0.0.0.0", port=5000)
