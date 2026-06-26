import cv2
import numpy as np
from insightface.app import FaceAnalysis

# 初始化模型（会自动下载模型）
app = FaceAnalysis(name='buffalo_l')
app.prepare(ctx_id=0, det_size=(640, 640))  # ctx_id=0 使用GPU


def compare_faces(img1_path, img2_path):
    img1 = cv2.imread(img1_path)
    img2 = cv2.imread(img2_path)

    faces1 = app.get(img1)
    faces2 = app.get(img2)

    if len(faces1) == 0 or len(faces2) == 0:
        return {"is_same": False, "confidence": 0, "error": "未检测到人脸"}

    # 取第一个检测到的人脸
    emb1 = faces1[0].embedding
    emb2 = faces2[0].embedding

    # 计算余弦相似度
    sim = np.dot(emb1, emb2) / (np.linalg.norm(emb1) * np.linalg.norm(emb2))

    # 常见阈值 0.4~0.6，可根据场景调整
    is_same = sim > 0.5
    return {"is_same": is_same, "similarity": float(sim)}


# 使用
result = compare_faces("/Users/zhangmingyou/Documents/learnpython/ren1.jpg", "/Users/zhangmingyou/Documents/learnpython/zhangmingyou2.jpg")
print(result)