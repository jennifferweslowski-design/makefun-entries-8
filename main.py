import os

STORY = (
    "Setiap malam, Nara menyalakan lentera kertas biru di jendela kamarnya untuk ayahnya, "
    "nelayan yang tak pernah pulang sejak badai tiga tahun lalu. Tetangga berbisik lentera "
    "itu hanya mengundang ngengat. Suatu malam angin memadamkannya, dan Nara menangis "
    "karena korek terakhirnya basah. Lalu ratusan ngengat berdatangan, sayap mereka "
    "bertabur serbuk emas bercahaya, membentuk jalan cahaya dari jendela menuruni bukit "
    "ke laut. Di ujung jalan itu sebuah perahu kecil muncul dari kabut. Ayahnya turun, "
    "basah kuyup dan tersenyum, memegang lentera kertas yang dulu hanyut. 'Aku mengikuti "
    "cahayamu,' katanya. Sejak malam itu Nara tetap menyalakan lentera birunya — bukan "
    "lagi untuk yang hilang, melainkan agar tak ada perahu lain yang tersesat pulang."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = " ".join(STORY.split())
    assert 1 <= len(text) <= 1000, len(text)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
