import cv2
import numpy as np
from insightface.app import FaceAnalysis
import easyocr


class IDCardFaceVerifier:
    def __init__(self):
        # 初始化InsightFace人脸分析器（使用buffalo_l模型，平衡速度与精度）[citation:4]
        self.face_app = FaceAnalysis(name='buffalo_l', providers=['CPUExecutionProvider'])
        self.face_app.prepare(ctx_id=-1)  # ctx_id=-1表示使用CPU，改为0可启用GPU

        # 初始化EasyOCR（支持中英文）
        self.reader = easyocr.Reader(['ch_sim', 'en'])

        # 相似度阈值（默认0.65，可根据场景调整）[citation:4]
        self.similarity_threshold = 0.65

    def extract_face_from_id_card(self, id_card_path):
        """
        从身份证照片中提取人脸图像和特征
        返回: (人脸图像, 特征向量)
        """
        # 读取身份证图片
        img = cv2.imread(id_card_path)
        if img is None:
            raise ValueError(f"无法读取图片: {id_card_path}")

        # 检测人脸
        faces = self.face_app.get(img)

        if len(faces) == 0:
            raise ValueError("身份证照片中未检测到人脸")

        if len(faces) > 1:
            print(f"警告: 检测到{len(faces)}张人脸，将使用面积最大的人脸")
            # 选择面积最大的人脸（通常是身份证上的人脸）
            faces = sorted(faces, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]), reverse=True)

        face = faces[0]

        # 提取人脸区域
        bbox = face.bbox.astype(int)
        face_img = img[bbox[1]:bbox[3], bbox[0]:bbox[2]]

        # 返回人脸图像和特征向量
        return face_img, face.embedding

    def extract_face_from_live_photo(self, photo_path):
        """
        从实际拍摄的照片中提取人脸特征
        返回: 特征向量
        """
        img = cv2.imread(photo_path)
        if img is None:
            raise ValueError(f"无法读取图片: {photo_path}")

        faces = self.face_app.get(img)

        if len(faces) == 0:
            raise ValueError("实际照片中未检测到人脸")

        if len(faces) > 1:
            print(f"警告: 检测到{len(faces)}张人脸，将使用面积最大的人脸")
            faces = sorted(faces, key=lambda x: (x.bbox[2] - x.bbox[0]) * (x.bbox[3] - x.bbox[1]), reverse=True)

        return faces[0].embedding

    def compare_faces(self, embedding1, embedding2):
        """
        计算两个人脸特征的相似度
        使用余弦相似度，值越接近1表示越相似[citation:4][citation:5]
        """
        similarity = np.dot(embedding1, embedding2) / (np.linalg.norm(embedding1) * np.linalg.norm(embedding2))
        return similarity

    def extract_id_card_info(self, id_card_path):
        """
        使用OCR提取身份证上的文字信息（姓名、身份证号等）
        """
        result = self.reader.readtext(id_card_path, detail=0)

        # 简单的信息提取（可根据实际输出优化）
        text = ' '.join(result)
        print(f"OCR识别结果: {text}")

        return text

    def verify(self, id_card_path, live_photo_path):
        """
        完整的人证比对流程
        返回: (是否同一人, 相似度, 详细信息)
        """
        print("=" * 50)
        print("开始人证比对...")

        # 1. 从身份证中提取人脸
        print("1. 正在处理身份证照片...")
        try:
            id_face_img, id_embedding = self.extract_face_from_id_card(id_card_path)
            print(f"   ✓ 身份证人脸提取成功，特征维度: {len(id_embedding)}")
        except Exception as e:
            return False, 0, {"error": f"身份证处理失败: {str(e)}"}

        # 2. 从实际照片中提取人脸
        print("2. 正在处理实际照片...")
        try:
            live_embedding = self.extract_face_from_live_photo(live_photo_path)
            print(f"   ✓ 实际照片人脸提取成功，特征维度: {len(live_embedding)}")
        except Exception as e:
            return False, 0, {"error": f"实际照片处理失败: {str(e)}"}

        # 3. 计算相似度
        similarity = self.compare_faces(id_embedding, live_embedding)
        print(f"3. 人脸相似度: {similarity:.4f}")

        # 4. 判断是否为同一人
        is_same = similarity >= self.similarity_threshold
        print(f"4. 判定结果: {'✓ 同一人' if is_same else '✗ 非同一人'}")

        # 5. 可选：OCR识别身份证信息
        print("5. 正在识别身份证文字信息...")
        try:
            ocr_text = self.extract_id_card_info(id_card_path)
        except Exception as e:
            ocr_text = f"OCR识别失败: {str(e)}"

        return is_same, similarity, {
            "similarity": similarity,
            "threshold": self.similarity_threshold,
            "id_card_face_detected": True,
            "live_face_detected": True,
            "ocr_text": ocr_text
        }


# ========== 使用示例 ==========
if __name__ == "__main__":
    # 初始化验证器
    verifier = IDCardFaceVerifier()

    # 执行人证比对
    # 请替换为实际的文件路径
    id_card_path = "id_card.jpg"  # 身份证照片路径
    live_photo_path = "live_photo.jpg"  # 实际拍摄的照片路径

    is_same, similarity, details = verifier.verify(id_card_path, live_photo_path)

    # 输出详细结果
    print("\n" + "=" * 50)
    print("最终验证结果:")
    print(f"  是否同一人: {'是' if is_same else '否'}")
    print(f"  相似度分数: {similarity:.4f}")
    print(f"  判定阈值: {details['threshold']}")

    # 根据相似度给出建议
    if similarity >= 0.75:
        print("  💚 高度可信 - 强烈建议通过验证")
    elif similarity >= 0.65:
        print("  💛 中等可信 - 建议通过，可进行人工复核")
    elif similarity >= 0.55:
        print("  🧡 低可信 - 建议拒绝或进行二次验证")
    else:
        print("  ❤️ 不可信 - 强烈建议拒绝")