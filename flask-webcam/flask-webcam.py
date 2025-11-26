from flask import Flask, jsonify, request, Response, render_template
import mock_data
import cv2

app = Flask(__name__, template_folder='templates')

#data = {"message": "Hello from Flask API!"}

@app.route('/index', methods=['GET','POST'])
def index():
    return render_template('index.html')

@app.route('/api/data', methods=['GET'])
def get_data():
    return jsonify(mock_data.got_details('doe', [20, 30, 40]))

# @app.route('/api/echo', methods=['POST'])
# def echo_data():
#     if request.is_json:
#         content = request.get_json()
#         return jsonify({"received": content}), 200
#     return jsonify({"error": "Request must be JSON"}), 400

def generate_frames():
    camera = cv2.VideoCapture(0) # 0 for default webcam
    while True:
        success, frame = camera.read()
        if not success:
            break
        else:
            ret, buffer = cv2.imencode('.jpg', frame)
            frame = buffer.tobytes()
            yield (b'--frame\r\n' b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')

@app.route('/video_feed')
def video_feed():
    return Response(generate_frames(), mimetype='multipart/x-mixed-replace; boundary=frame')


if __name__ == '__main__':
    # app.run(debug=True) # debug=True is for development only, not production
    app.run(host='127.0.0.1', debug=True,port="5000")
