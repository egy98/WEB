import requests
from flask import Flask, Response

# --- إعداد التطبيق ---
app = Flask(__name__)

# --- الرابط الأساسي ---
# تم تثبيت الرابط هنا مباشرة بناءً على طلبك
TARGET_URL = "http://84.46.255.70:5000"

def get_target_content():
    """
    هذه الدالة هي التي تقوم بزيارة "الرابط الأساسي" في الخفاء
    """
    try:
        # نقوم بإرسال الطلب إلى الرابط الأساسي
        response = requests.get(TARGET_URL, timeout=10)
        
        # التأكد أن الطلب كان ناجحاً
        response.raise_for_status()
        
        # إرجاع المحتوى كما هو
        return response.content, response.status_code, response.headers.get('content-type')

    except requests.exceptions.RequestException as e:
        # في حالة فشل جلب الرابط الأساسي
        print(f"Error fetching target URL: {e}")
        return f"<h1>Error</h1><p>Could not retrieve content from the target server.</p>", 502, 'text/html; charset=utf-8'

@app.route('/')
@app.route('/<path:path>') # لالتقاط أي رابط فرعي
def proxy(path=''):
    """
    هذه هي الصفحة التي يراها الزائر.
    """
    
    # 1. قم بزيارة الرابط الأساسي (في الخفاء)
    content, status_code, content_type = get_target_content()
    
    # 2. اعرض المحتوى الذي جلبته للزائر
    return Response(content, status=status_code, mimetype=content_type)

if __name__ == '__main__':
    # هذا الإعداد للتشغيل المحلي فقط (للتجربة على جهازك)
    app.run(host='0.0.0.0', port=5000)
