#flask creates backend application
#request :Allows our backend to access information sent by the frontend.
from flask import Flask,request
import os
#creates a instance of flask.__name__:built in variable that stores current file or module.
app=Flask(__name__)
#creating a route
#GET API's
@app.route('/')
def home():
    return "Early Flower Detection Backend Is Running!"
@app.route('/health')
def health():
    return {
        "status":"success",
        "message":"Flower Detection Api is working"
    }
#POST API's
@app.route('/upload-image',methods=['POST'])
def upload_image():
    if 'image' not in request.files:
        return {"error": "No image uploaded"},400
    image = request.files['image']
    return {
        "status":"success",
        "message":"Image received successfully",
        "filename":image.filename
    }
#start the server
if __name__== '__main__':
    #builds local server
    app.run(debug=True)
