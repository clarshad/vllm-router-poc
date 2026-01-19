# Copyright 2024-2025 The Turiyam AI Authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from fastapi import APIRouter, BackgroundTasks, File, Form, Request, UploadFile
from fastapi.responses import JSONResponse
from typing import List, Optional

from vllm_router.log import init_logger
from vllm_router.services.request_service.request import route_general_request

images_router = APIRouter()

logger = init_logger(__name__)


@images_router.post("/v1/images/generations")
async def route_image_generation(request: Request, background_tasks: BackgroundTasks):
    """
    Route image generation requests to backend.
    
    Creates an image given a prompt.
    
    Endpoint: POST /v1/images/generations
    
    Parameters (JSON body):
    - prompt: A text description of the desired image(s)
    - model: The model to use (dall-e-2, dall-e-3, gpt-image-1, etc.)
    - n: Number of images to generate (1-10)
    - quality: Quality of image (standard, hd, high, medium, low, auto)
    - response_format: url or b64_json
    - size: Size of generated images (256x256, 512x512, 1024x1024, etc.)
    - style: Style for dall-e-3 (vivid or natural)
    - user: End-user identifier
    """
    logger.debug("Received image generation request")
    return await route_general_request(
        request, "/v1/images/generations", background_tasks
    )


@images_router.post("/v1/images/edits")
async def route_image_edit(
    request: Request,
    background_tasks: BackgroundTasks,
):
    """
    Route image edit requests to backend.
    
    Creates an edited or extended image given an original image and a prompt.
    
    Endpoint: POST /v1/images/edits
    
    Parameters (multipart/form-data):
    - image: The image to edit (PNG, required)
    - prompt: Text description of desired edit
    - mask: Optional mask image (PNG) indicating areas to edit
    - model: Model to use (dall-e-2, gpt-image-1, etc.)
    - n: Number of images to generate
    - size: Size of generated images
    - response_format: url or b64_json
    - user: End-user identifier
    """
    logger.debug("Received image edit request")
    
    # For multipart/form-data requests, we need to handle them specially
    # The route_general_request function should handle forwarding the multipart data
    return await route_general_request(
        request, "/v1/images/edits", background_tasks
    )


@images_router.post("/v1/images/variations")
async def route_image_variation(
    request: Request,
    background_tasks: BackgroundTasks,
):
    """
    Route image variation requests to backend.
    
    Creates a variation of a given image.
    
    Endpoint: POST /v1/images/variations
    
    Parameters (multipart/form-data):
    - image: The image to create variation from (PNG, required, square)
    - model: Model to use (currently only dall-e-2 supported)
    - n: Number of images to generate (1-10)
    - response_format: url or b64_json
    - size: Size of generated images (256x256, 512x512, 1024x1024)
    - user: End-user identifier
    """
    logger.debug("Received image variation request")
    
    return await route_general_request(
        request, "/v1/images/variations", background_tasks
    )
