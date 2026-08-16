from image_proxy import get_image, local_cache


def test_image_is_cached():
    local_cache.clear()

    first_result = get_image("nginx:latest")
    second_result = get_image("nginx:latest")

    assert first_result == second_result
    assert "nginx:latest" in local_cache


def test_different_images_are_cached_separately():
    local_cache.clear()

    get_image("nginx:latest")
    get_image("redis:latest")

    assert "nginx:latest" in local_cache
    assert "redis:latest" in local_cache
