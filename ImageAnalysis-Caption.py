# pip install azure-ai-vision-imageanalysis
from azure.ai.vision.imageanalysis import ImageAnalysisClient
from azure.ai.vision.imageanalysis.models import VisualFeatures
from azure.core.credentials import AzureKeyCredential
import json

endpoint = "https://visionasp.cognitiveservices.azure.com/"
key = ""
image_url = "https://github.com/user-attachments/assets/68628fa0-b5d0-4b20-9869-a0de9c6c3175"

client = ImageAnalysisClient(
    endpoint=endpoint,
    credential=AzureKeyCredential(key)
)

result = client.analyze_from_url( 
    image_url=image_url,
    visual_features=[VisualFeatures.CAPTION],
    language="en",
    gender_neutral_caption=True
)

try:
    if hasattr(result, "as_dict"):
        result_dict = result.as_dict()
    else:
        result_dict = result
    
    print("Response JSON:")
    print(json.dumps(result_dict, indent=2))
    print("\n")
except Exception as exception:
    print(f"Exception: {str(exception)}")
    
'''
OUTPUT:
{
  "modelVersion": "2023-10-01",
  "captionResult": {
    "text": "a child holding a black bag",
    "confidence": 0.7769944667816162
  },
  "metadata": {
    "width": 3024,
    "height": 4032
  }
}
'''