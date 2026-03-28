# Тестовое задание для ЮТФ
# Как запустить
## Установите Make (GNU Make) в Linux
 
> Для удобства был написан Makefile.

---

## Установка make

### Ubuntu / Debian

```bash
sudo apt update
sudo apt install make
```

### Fedora

```bash
sudo dnf install make
```

### ArchLinux

```bash
sudo pacman -S make
```

---

## Установка docker и docker-compose

>Способ установки docker и docker-compose описан на официальном сайте по ссылке [Официальный сайт Docker](https://docs.docker.com/compose/install/)

## Запуск проекта

Для удобства был написан Makefile.

Для просмотра всех доступных команд:
```bash
sudo make help
```

Для запуска docker-compose:
```bash
sudo make build
```

Для удаления всех контейнеров и volume`ов:
```bash
sudo make down
```

Для создания миграций (потребует перезапуск контейнера):
```bash
sudo make makemigrations
```

Для применения миграций (работает только при запущенном контейнере):
```bash
sudo make migrate
```
