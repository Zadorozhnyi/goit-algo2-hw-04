from trie import Trie

class Homework(Trie):
    def count_words_with_suffix(self, pattern) -> int:
        # Перевірка вхідних даних
        if not isinstance(pattern, str):
            raise ValueError("Pattern must be a string")
        
        # Збираємо всі слова з Trie
        words = []
        self._collect_words(self.root, "", words)
        
        # Підраховуємо слова, що закінчуються на pattern
        count = 0
        for word in words:
            if word.endswith(pattern):
                count += 1
        return count

    def has_prefix(self, prefix) -> bool:
        # Перевірка вхідних даних
        if not isinstance(prefix, str):
            raise ValueError("Prefix must be a string")
        
        # Перевіряємо наявність префікса
        node = self.root
        for char in prefix:
            if char not in node.children:
                return False
            node = node.children[char]
        return True

    def _collect_words(self, node, current_word, words):
        # Рекурсивний збір всіх слів
        if node.is_end:
            words.append(current_word)
        for char, child in node.children.items():
            self._collect_words(child, current_word + char, words)

if __name__ == "__main__":
    trie = Homework()
    words = ["apple", "application", "banana", "cat"]
    for i, word in enumerate(words):
        trie.put(word, i)

    # Перевірка кількості слів, що закінчуються на заданий суфікс
    assert trie.count_words_with_suffix("e") == 1  # apple
    assert trie.count_words_with_suffix("ion") == 1  # application
    assert trie.count_words_with_suffix("a") == 1  # banana
    assert trie.count_words_with_suffix("at") == 1  # cat

    # Перевірка наявності префікса
    assert trie.has_prefix("app") == True  # apple, application
    assert trie.has_prefix("bat") == False
    assert trie.has_prefix("ban") == True  # banana
    assert trie.has_prefix("ca") == True  # cat

    # Додаткові тести для перевірки обробки помилок
    try:
        trie.count_words_with_suffix(123)
        assert False, "Should raise ValueError"
    except ValueError:
        pass

    try:
        trie.has_prefix(None)
        assert False, "Should raise ValueError"
    except ValueError:
        pass

    # Тест на відсутність слів
    assert trie.count_words_with_suffix("xyz") == 0
    assert trie.has_prefix("xyz") == False

    # Тест на порожній паттерн
    assert trie.count_words_with_suffix("") == 4  # всі слова закінчуються на ""
    assert trie.has_prefix("") == True  # порожній префікс завжди існує

    print("All additional tests passed!")



"""
python task_2.py
All additional tests passed!
"""