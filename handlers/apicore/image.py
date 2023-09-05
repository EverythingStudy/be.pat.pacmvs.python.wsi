"""
Image API
"""
from common.util import (
    json_response,
    get_argument
)
from common.error import CME
from common.log import report_capture
from logic.image import ImageProxy


def get_list():
    try:
        page_size = int(get_argument("pageSize", 10))
        page_number = int(get_argument("pageNumber", 1))
        start_index = (page_number - 1) * page_size
        end_index = page_number * page_size
        image_id = int(get_argument("imageId", 0))
        image_name = get_argument("imageName")
    except:
        report_capture()
        return json_response(CME.ERROR_PARAMS_INVALID)

    total, images = ImageProxy.get_list(
        {
            "title": image_name,
            # "image_id": image_id
        },
        start_index,
        end_index
    )

    return json_response(data={
        "total": total,
        "images": images,
    })


def get_detail(image_id):
    image = ImageProxy.get_by_image_id(image_id)
    # ImageProxy.update_view(image_id, 1)
    return json_response(data={
        "image": image.cvt_info(),
    })


def get_detail_data(image_id):
    image = ImageProxy.get_by_image_id(image_id)
    return image.cvt_info()
