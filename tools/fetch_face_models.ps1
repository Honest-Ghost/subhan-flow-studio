# Downloads the OpenCV Zoo face models used by tools/face_score.py (not stored in git).
$d = Join-Path $PSScriptRoot "face_models"; New-Item -ItemType Directory -Force $d | Out-Null
Invoke-WebRequest "https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx" -OutFile "$d\face_detection_yunet_2023mar.onnx"
Invoke-WebRequest "https://github.com/opencv/opencv_zoo/raw/main/models/face_recognition_sface/face_recognition_sface_2021dec.onnx" -OutFile "$d\face_recognition_sface_2021dec.onnx"
Get-ChildItem $d
