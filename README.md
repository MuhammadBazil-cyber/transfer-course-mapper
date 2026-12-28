# Transfer Course Mapper
Its a live web application made for Harper college students planning on transfering to UIUC. It tells harper students what to take next, and which of their courses won't transfer to UIUC's Math and CS program. 

## Try it live
https://harper-mapper.streamlit.app

## How it works
Two CSVs hold the data, one for how Harper courses transfer, one for UIUC's requirements. Mapper.py matches what you've taken and works out what's missing. And app.py is the Streamlit page on top. Typed course codes get normalized, so mth200 and MTH 200 both match.

## Run it youself
```
git clone https://github.com/YOUR-USERNAME/transfer-course-mapper.git
cd transfer-course-mapper
pip install -r requirements.txt
streamlit run app.py
```

## What's next
It will have more schools and courses in the future.