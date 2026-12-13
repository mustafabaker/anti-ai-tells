## Landing page

Notes you can find again

Nook keeps notes on your device and brings a note back when you search its title or its text. You write in plain text and link one note to the next.

- Search runs over titles and note text while you type. Enter half a sentence you remember and the matching note appears in the list.
- A link lives inside the sentence that needs it. Press it and Nook opens the note it names.
- Export puts every note in order into one file. That file opens in a plain text editor, so your notes stay readable outside Nook.

We made Nook for people who write short notes often and lose them among folders of unrelated files. It opens to a blank page and saves each note on the device as you type.

## Code

```python
def summarize(items):
    """Average a list of numbers; return a formatted string.

    Raises:
        ValueError: If the list is empty.
        TypeError: If any item is not a number.
    """
    if not items:
        raise ValueError("Cannot summarize an empty list.")

    for item in items:
        if not isinstance(item, (int, float)):
            raise TypeError(f"All items must be numbers, got {type(item).__name__}: {item!r}")

    average = sum(items) / len(items)
    return f"The average of {len(items)} item(s) is {average:.2f}."
```

## العربية

نوك تطبيق لتدوين الملاحظات، ويبحث في العناوين والمتون ويعرض النتائج أثناء الكتابة في خانة البحث. يصل التطبيق ملاحظة بملاحظة أخرى برابط يضغطه القارئ للانتقال بين الملاحظتين، ويجد القارئ المعلومة في الموضع الأول من دون أن يكتب الرابط مرة أخرى. تُحفظ الملاحظة على الجهاز لحظة كتابتها، وتُصدَّر الملاحظات إلى ملف واحد عند الحاجة.
