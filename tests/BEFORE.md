## Landing page

### Your thoughts, beautifully organized.

Nook is the elegant note-taking app that seamlessly helps you capture, organize, and rediscover your ideas — anytime, anywhere, on any device.

**Capture effortlessly**
Jot down thoughts in seconds with a clean, distraction-free editor that gets out of your way. Nook's intuitive interface lets you focus on what matters: your ideas.

**Organize intelligently**
Folders, tags, and smart search work together seamlessly to keep everything in its place. Find any note in an instant, even months later.

**Sync everywhere**
Your notes are instantly available across phone, tablet, and desktop. Start a thought on one device and pick it up on another without missing a beat.

**Why us?**

In a world full of cluttered apps and overwhelming features, Nook stands out by doing one thing exceptionally well. We've crafted a powerful yet simple experience that respects your time and your thoughts. Whether you're a student, a writer, a professional, or simply someone with lots of ideas, Nook empowers you to think clearer and work smarter. Join thousands of happy users who have made Nook their second brain.

## Code

```python
def summarize(items):
    """
    Average a list of numbers and return a formatted string summary.

    Args:
        items: A list of numbers to summarize.

    Returns:
        A formatted string describing the average of the items.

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

يقدم تطبيق Nook تجربة متكاملة ومبتكرة في مجال تدوين الملاحظات وتنظيم الأفكار، حيث يجمع بين البساطة والأناقة والقوة في آنٍ واحد. يتيح لك التطبيق التقاط أفكارك بسرعة وسهولة عبر واجهة نظيفة وخالية من المشتتات، وتنظيم ملاحظاتك باستخدام المجلدات والوسوم والبحث الذكي، كما يضمن مزامنة فورية لملاحظاتك عبر جميع أجهزتك، سواء كنت طالبًا أو كاتبًا أو محترفًا، ليصبح Nook رفيقك المثالي لتوثيق أفكارك واسترجاعها في أي وقت ومكان.
