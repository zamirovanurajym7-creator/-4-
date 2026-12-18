from abc import ABC, abstractmethod


class FileType(ABC):
    @abstractmethod
    def open_action(self) -> str: pass

    @abstractmethod
    def size_bytes(self) -> int: pass

    @abstractmethod
    def preview(self) -> str: pass

    def describe(self):
        n = self.__class__.__name__
        return (f'{n:10s} | {self.preview():52s} | '
                f'{self.size_bytes() / 1024:12.1f} КБ')


class TextFile(FileType):
    def __init__(self, lines, chars, encoding):
        self.lines = lines        # количество строк
        self.chars = chars        # количество символов
        self.encoding = encoding  # кодировка

    def open_action(self):
        return 'Открыть в текстовом редакторе'

    def size_bytes(self):
        bytes_per_char = {'ascii': 1, 'utf-8': 2, 'utf-16': 2}
        return self.chars * bytes_per_char[self.encoding]

    def preview(self):
        return (f'Текст: {self.lines} строк, {self.chars} символов, '
                f'{self.encoding}')


class ImageFile(FileType):
    def __init__(self, width, height, image_format, color_depth):
        self.width = width                # ширина, пикселей
        self.height = height              # высота, пикселей
        self.image_format = image_format  # формат
        self.color_depth = color_depth    # цветовая глубина, бит

    def open_action(self):
        return 'Открыть в просмотрщике изображений'

    def size_bytes(self):
        return self.width * self.height * self.color_depth // 8

    def preview(self):
        return (f'Изображение {self.width}x{self.height}, '
                f'{self.image_format}, {self.color_depth} бит')


class AudioFile(FileType):
    def __init__(self, duration, bitrate, channels):
        self.duration = duration  # длительность, сек
        self.bitrate = bitrate    # битрейт, кбит/с
        self.channels = channels  # моно/стерео

    def open_action(self):
        return 'Воспроизвести в аудиоплеере'

    def size_bytes(self):
        return self.duration * self.bitrate * 1000 // 8

    def preview(self):
        return (f'Аудио {self.duration} сек, {self.bitrate} кбит/с, '
                f'{self.channels}')


class VideoFile(FileType):
    def __init__(self, duration, resolution, fps, codec):
        self.duration = duration      # длительность, сек
        self.resolution = resolution  # разрешение, например '1920x1080'
        self.fps = fps                # кадров в секунду
        self.codec = codec            # кодек

    def open_action(self):
        return 'Воспроизвести в видеоплеере'

    def size_bytes(self):
        w, h = map(int, self.resolution.split('x'))
        return int(w * h * self.fps * 0.1 / 8 * self.duration)

    def preview(self):
        return (f'Видео {self.duration} сек, {self.resolution}, '
                f'{self.fps} fps, {self.codec}')


# Полиморфный обход
files = [
    TextFile(120, 4800, 'utf-8'),
    ImageFile(1920, 1080, 'PNG', 24),
    AudioFile(180, 320, 'стерео'),
    VideoFile(60, '1920x1080', 30, 'H.264'),
]

print('─' * 90)
for f in files:
    print(f.open_action())
    print(f.describe())
    print()
print('─' * 90)

total = sum(f.size_bytes() for f in files)
max_f = max(files, key=lambda f: f.size_bytes())
sorted_f = sorted(files, key=lambda f: f.size_bytes())

print(f'Суммарный размер: {total / 1024 / 1024:.2f} МБ')
print(f'Самый большой файл: {max_f.describe()}')
print('Отсортировано по размеру:')
for f in sorted_f:
    print(' ', f.describe())