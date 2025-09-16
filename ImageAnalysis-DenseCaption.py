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
    visual_features=[VisualFeatures.DENSE_CAPTIONS],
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
  "denseCaptionsResult": {
    "values": [
      {
        "text": "a child holding a black bag",
        "confidence": 0.7769944667816162,
        "boundingBox": {
          "x": 0,
          "y": 0,
          "w": 3024,
          "h": 4032
        }
      },
      {
        "text": "a person holding a black bag",
        "confidence": 0.8362765312194824,
        "boundingBox": {
          "x": 637,
          "y": 1282,
          "w": 1103,
          "h": 824
        }
      },
      {
        "text": "a person posing for a picture",
        "confidence": 0.7554030418395996,
        "boundingBox": {
          "x": 366,
          "y": 388,
          "w": 469,
          "h": 924
        }
      },
      {
        "text": "a person wearing a white shirt and pants",
        "confidence": 0.6932511925697327,
        "boundingBox": {
          "x": 0,
          "y": 278,
          "w": 511,
          "h": 1268
        }
      },
      {
        "text": "a person holding a bag",
        "confidence": 0.7937735319137573,
        "boundingBox": {
          "x": 747,
          "y": 518,
          "w": 1188,
          "h": 2461
        }
      },
      {
        "text": "a close up of a shoe",
        "confidence": 0.8648386001586914,
        "boundingBox": {
          "x": 1495,
          "y": 2697,
          "w": 446,
          "h": 279
        }
      },
      {
        "text": "a person's leg and white sneakers",
        "confidence": 0.6868646740913391,
        "boundingBox": {
          "x": 1304,
          "y": 2580,
          "w": 639,
          "h": 396
        }
      },
      {
        "text": "a person's legs in blue pants",
        "confidence": 0.7502108812332153,
        "boundingBox": {
          "x": 1236,
          "y": 2085,
          "w": 445,
          "h": 660
        }
      },
      {
        "text": "a close-up of a sign",
        "confidence": 0.8601816892623901,
        "boundingBox": {
          "x": 485,
          "y": 37,
          "w": 665,
          "h": 220
        }
      },
      {
        "text": "a person holding a bag",
        "confidence": 0.8267374634742737,
        "boundingBox": {
          "x": 0,
          "y": 1197,
          "w": 2945,
          "h": 2745
        }
      }
    ]
  },
  "metadata": {
    "width": 3024,
    "height": 4032
  }
}
'''