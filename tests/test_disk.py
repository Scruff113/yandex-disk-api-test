import requests


def test_get_disk_info(base_url, headers):
    response = requests.get(base_url, headers=headers)

    assert response.status_code == 200

    data = response.json()

    assert "total_space" in data
    assert "used_space" in data


def test_create_and_get_folder(base_url, headers, test_folder):
    # удаляем папку, чтобы тест не падал
    requests.delete(
        f"{base_url}/resources",
        headers=headers,
        params={"path": test_folder, "permanently": True}
    )

    create_response = requests.put(
        f"{base_url}/resources",
        headers=headers,
        params={"path": test_folder}
    )
    assert create_response.status_code in (201, 409)

    get_response = requests.get(
        f"{base_url}/resources",
        headers=headers,
        params={"path": test_folder}
    )
    assert get_response.status_code == 200

    data = get_response.json()
    assert data["name"] == test_folder


def test_copy_and_delete_folder(base_url, headers, test_folder):
    copy_path = f"{test_folder}_copy"

    copy_response = requests.post(
        f"{base_url}/resources/copy",
        headers=headers,
        params={
            "from": test_folder,
            "path": copy_path
        }
    )
    assert copy_response.status_code in (201, 202)

    get_copy = requests.get(
        f"{base_url}/resources",
        headers=headers,
        params={"path": copy_path}
    )
    assert get_copy.status_code == 200

    delete_main = requests.delete(
        f"{base_url}/resources",
        headers=headers,
        params={"path": test_folder, "permanently": True}
    )
    assert delete_main.status_code in (202, 204)

    delete_copy = requests.delete(
        f"{base_url}/resources",
        headers=headers,
        params={"path": copy_path, "permanently": True}
    )
    assert delete_copy.status_code in (202, 204)