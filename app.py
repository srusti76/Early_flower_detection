#flask creates backend application
#request :Allows our backend to access information sent by the frontend.
from flask import Flask,request
import os
#werkzeug.utils helps flask to handle https ,url requests
from werkzeug.utils import secure_filename

#creates a instance of flask.__name__:built in variable that stores current file or module.
app=Flask(__name__)
UPLOAD_FOLDER='uploads'
app.config['UPLOAD_FOLDER']=UPLOAD_FOLDER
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
    filename = secure_filename(image.filename)
    file_path= os.path.join(app.config['UPLOAD_FOLDER'],filename)
    image.save(file_path)
    if not image.filename.lower().endswith(('.jpg','.jpeg','.png')):
                 return {"error":"Please upload a valid image"},400
    return {
        "status":"success",
        "message":"Image received successfully",
        "filename":image.filename
    } 

#start the server
if __name__== '__main__':
    #builds local server
    app.run(debug=True)

