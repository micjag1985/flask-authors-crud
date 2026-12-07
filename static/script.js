// 1. WYSZUKIWANIE NA ŻYWO (filtrowanie listy w przeglądarce)
function filterAuthors() {
    const searchInput = document.getElementById('searchInput');
    const filterText = searchInput.value.toLowerCase().trim();
    const items = document.querySelectorAll('#authorsList li');
    const liveMessage = document.getElementById('liveNotFound');

    let visibleCount = 0;

    items.forEach(function (item) {
        // Pobieramy tekst z wiersza (imię i nazwisko autora)
        const authorName = item.querySelector('.author-name').textContent.toLowerCase();

        if (authorName.includes(filterText)) {
            item.style.display = 'flex'; // Pokaż pasujący rekord
            visibleCount++;
        } else {
            item.style.display = 'none'; // Ukryj niepasujący
        }
    });

    // Pokaż lub ukryj komunikat o braku wyników
    if (liveMessage) {
        liveMessage.style.display = (visibleCount === 0 && items.length > 0) ? 'block' : 'none';
    }
}

// Resetowanie wyszukiwarki przyciskiem
function resetLiveSearch() {
    const searchInput = document.getElementById('searchInput');
    searchInput.value = '';
    filterAuthors();
}

// 2. POTWIERDZENIE USUNIĘCIA REKORDU
function confirmDelete(authorName) {
    return confirm('Czy na pewno chcesz usunąć autora: ' + authorName + '?');
}

// 3. WALIDACJA PRZED DODANIEM AUTORA
function validateAddForm() {
    const nameInput = document.getElementById('newAuthorInput');
    const value = nameInput.value.trim();

    if (value.length < 3) {
        alert('Imię i nazwisko autora musi mieć minimum 3 znaki!');
        return false; // Zatrzymuje wysłanie formularza do Pythona
    }
    return true; // Pozwala wysłać formularz
}