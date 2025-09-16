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
    visual_features=[VisualFeatures.OBJECTS],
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
  "metadata": {
    "width": 3024,
    "height": 4032
  },
  "objectsResult": {
    "values": [
      {
        "boundingBox": {
          "x": 0,
          "y": 341,
          "w": 497,
          "h": 1169
        },
        "tags": [
          {
            "name": "person",
            "confidence": 0.748
          }
        ]
      },
      {
        "boundingBox": {
          "x": 360,
          "y": 394,
          "w": 448,
          "h": 1010
        },
        "tags": [
          {
            "name": "person",
            "confidence": 0.698
          }
        ]
      },
      {
        "boundingBox": {
          "x": 997,
          "y": 598,
          "w": 539,
          "h": 846
        },
        "tags": [
          {
            "name": "person",
            "confidence": 0.768
          }
        ]
      },
      {
        "boundingBox": {
          "x": 1192,
          "y": 2111,
          "w": 566,
          "h": 778
        },
        "tags": [
          {
            "name": "person",
            "confidence": 0.556
          }
        ]
      }
    ]
  }
}
'''