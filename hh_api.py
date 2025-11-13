import requests

url = "https://api.hh.ru/vacancies"

def get_vac(keyworld = 'python', area = 1, pages = 5):
    # Получаем вакансии с HH Api
    all_vac = []

    for page in range(pages):
        params = {
            "text": keyworld,
            "area": area,
            "page": page,
            "per_page": 100,
        }
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()

        all_vac.extend(data["items"])

    return all_vac

if __name__=="__main__":
    vac = get_vac("python", area=1,pages=1)
    print(f"Найдено {len(vac)} вакансий")
    print(vac[0].keys())