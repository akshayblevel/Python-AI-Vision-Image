# pip install azure-ai-vision-imageanalysis
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
import json

endpoint = "https://visionasp.cognitiveservices.azure.com/"
key = ""
image_url = "https://github.com/user-attachments/assets/1beaebcb-3515-4c88-8e94-e9061e6dcf7e"

client = ImageAnalysisClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

try:
    result = client.analyze_from_url(
        image_url=image_url,
        visual_features=[VisualFeatures.READ]
    )

    result_dict = getattr(result, "as_dict", lambda: result)()

    read_result = result_dict.get("readResult", {})
    blocks = read_result.get("blocks", [])

    if not blocks:
        print("No text found in image.")
    else:
        extracted_text = "\n".join(
            line["text"]
            for block in blocks
            for line in block.get("lines", [])
        )
        print("Extracted Text:\n")
        print(f"\033[92m{extracted_text}\033[0m\n")

except Exception as ex:
    print(f"Exception: {ex}")
    
'''
OUTPUT:
P
PYTHON
Verify this certificate's authenticity at
INSTITUTE
verify.openedg.org:
U7Ax. 74jr. V1sD
OpenEDG | OPEN EDUCATION AND DEVELOPMENT GROUP
CERTIFICATE
Exam Code: PCEP-30-02
of proficiency in the
Date Certified: January 28, 2024
Python programming language
Scope:
Akshaykumar S Patel
· Computer Programming and Python Fundamentals (18%)
· Control Flow - Conditional Blocks and Loops (28%)
· Data Collections - Lists, Tuples, Dictionaries, and Strings (26%)
PCEP - Certified Entry-Level Python Programmer
· Functions and Exceptions (28%)
(Exam PCEP-30-0x)
ev
P
Boguslawsler
OpenEDG
Python Institute
Christopher Boguslawski
*
President, Python Institute
w W
CEP
e
'''