# books = soup.find_all('article', class_='product_pod')

# for book in books:
#     link = book.find('a')
#     if link and link.has_attr('href'):
#         book_url = url + link['href']
#     print(book_url)




import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def parse_books():
    url = "https://books.toscrape.com/"
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'lxml')
        books = soup.find_all('article', class_='product_pod')
        print(f"Найдено книг: {len(books)}")

        books_data = []

        # Парсим каждую книгу
        for book in books:
            try:
                title_element = book.find('h3').find('a')
                title = title_element.get('title', 'Нет названия')

                price_element = book.find('p', class_='price_color')
                price = price_element.text if price_element else 'Нет цены'
                
                rating_element = book.find('p', class_='star-rating')
                rating = rating_element.get('class')[1] if rating_element else 'Нет рейтинга'

                link = url + title_element.get('href', '') if title_element else ''
                
                books_data.append({
                    'title': title,
                    'price': price,
                    'rating': rating,
                    'link': link
                })

                print(f"📖 {title}")
                print(f"💰 {price}")
                print(f"⭐ {rating}")
                print(f"🔗 {link}")
                print("-" * 50)
                
            except Exception as e:
                print(f"Ошибка при парсинге книги: {e}")
                continue  # Переходим к следующей книге
                
        return books_data  #  return ДОЛЖЕН БЫТЬ ЗДЕСЬ!
        
    except Exception as e:
        print(f"Ошибка при запросе к сайту: {e}")
        return []

# Запускаем парсер
if __name__ == "__main__":
    print("🔍 Начинаем парсинг книг...")
    books = parse_books()
    
    if books:
        df = pd.DataFrame(books)
        print("\n📊 Результаты:")
        print(df.head())
        
        df.to_csv('books.csv', index=False, encoding='utf-8')
        print("💾 Данные сохранены в books.csv")
    else:
        print("❌ Не удалось получить данные")
    