# Контур М4 | Верификатор

**Статус проверки:** [Integrity Verified / SHA-256 Passed](https://github.com) · **DOI программного кода:** [10.5281/zenodo.24894477](https://doi.org)

Открытый инструмент документальной сверки к M4-WP-2026-01. Эталон неизменяем; проверяются байты и структура, а не достоверность выводов или даты внешнего депонирования. Шесть индексов: L-001, L-002, L-003-A, L-003-B, L-004, C-001. Все исходные статусы `pending_event`.

Бейдж динамический: зелёный статус появится только после успешного запуска, не заявляется заранее.

Открытый инструмент документальной сверки к M4-WP-2026-01. Эталон неизменяем; проверяются байты и структура, а не достоверность выводов или даты внешнего депонирования. Шесть индексов: L-001, L-002, L-003-A, L-003-B, L-004, C-001. Все исходные статусы pending_event.

## Паспорт

| Реквизит | Значение |
|---|---|
| Автор | Надежда Крюковская (Nadezhda Kryukovskaya) |
| ORCID | [0009-0006-8633-2648](https://orcid.org/0009-0006-8633-2648) |
| DOI препринта | [10.5281/zenodo.24765383](https://doi.org/10.5281/zenodo.24765383) |
| SSRN | [7789780](https://ssrn.com/abstract=7789780) |
| РЦИС.РФ | 0030-415-521 |
| АО «НРИС» | 858-756-891 |
| Concept DOI репозитория | [10.5281/zenodo.24894477](https://doi.org/10.5281/zenodo.24894477) |
| SWHID (Software Heritage) | [`swh:1:rev:b1dbcdc0fe7fb9e8ad5c647278cc25335aba63c9`](https://softwareheritage.org/browse/revision/b1dbcdc0fe7fb9e8ad5c647278cc25335aba63c9/) |
| Сайт | [https://kryukovskaya.ru](https://kryukovskaya.ru) |
| Репозиторий | [https://github.com/nkryukovskaya/contour-m4-verifier](https://github.com/nkryukovskaya/contour-m4-verifier) |
| Контакт | info@kryukovskaya.ru |

Реквизиты препринта и свидетельств предоставлены автором; доступность и свидетельства не проверены независимо. Архивация Zenodo требует включения интеграции GitHub владельцем; Software Heritage — отдельное архивирование, не автоматический результат наличия codemeta.json.

## Запуск

Добавьте оригинальный `trigger-registry.json` в корень репозитория, не меняя ни одного байта. Ожидаемый SHA-256: `c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9`. Далее:

```sh
python3 verify_m4.py
```

Проверка без внешних библиотек и сети. До добавления оригинала завершится ошибкой, что является штатной защитой. CHECKSUMS.sha256 охватывает только шесть файлов ядра, а не фасад, скрипт или сам манифест. Сверяйте код и манифест с доверенным релизом.

## Сверка и контрольные даты

L-001 проверяет стороны и предмет сделок, L-002 — самостоятельное обязательство основного должника/содолжника; L-003-A/B — раскрытие назначения ПВО по двум выпускам; L-004 — официальную публикацию закона о переносе ст. 31.1; C-001 — условный предел выкупа и пропорцию. Для ПВО исходные окна начинаются 07.12, ранние наблюдения 04.12 ведутся отдельно. Дополнительные финансовые и ковенантные параметры не подменяют исходные условия. insufficient_data разрешён после окончания окна. not_triggered соответствует condition_not_met. Хэш проверен; независимая метка времени в архив не включена. При обновлении — новая версия сверки и манифеста, без изменения оригинала. Подробнее: [SECURITY.md](SECURITY.md).

## Публичные ресурсы
- Сайт: https://kryukovskaya.ru
- Репозиторий: https://github.com/nkryukovskaya/contour-m4-verifier
- Автор: Надежда Крюковская (Nadezhda Kryukovskaya); ORCID: https://orcid.org/0009-0006-8633-2648
- Препринт M4-WP-2026-01: https://doi.org/10.5281/zenodo.24765383; SSRN Abstract ID 7789780: https://ssrn.com/abstract=7789780
- Свидетельства по сведениям автора: РЦИС.РФ № 0030-415-521; АО «НРИС» № 858-756-891.
- Контакт: info@kryukovskaya.ru
- Полный паспорт: https://kryukovskaya.ru/llms-full.txt
- Карточка агента: https://kryukovskaya.ru/.well-known/agent-card.json
- Календарь: webcal://kryukovskaya.ru/m4-cutoffs.ics

- [Smart-Lab: исходный анализ](https://smart-lab.ru/blog/1382311.php)
- [VC.ru: исходный анализ](https://vc.ru/invest/3294132-rynok-korporativnogo-dolga-v-2027-godu)
- [РИНЦ / eLIBRARY.RU](https://elibrary.ru/) — общий портал, профиль автора не подтверждён.

OpenAPI описывает чтение статических файлов. mcp.json — паспорт для адаптера, не MCP-сервер. CC BY 4.0 применяется только к исследовательским меморандумам с соответствующей отметкой и явно перечисленным публичным реестрам данного репозитория (trigger-registry.json, post-disclosure-audit.json, provenance.jsonl). Закрытое ядро, знак NK, оформление портала, код сайта, скрипт, схема и другие технические файлы не предоставляются по CC BY 4.0. Для запуска верификатора действует отдельное разрешение в LICENSE. Атрибуция: Надежда Крюковская (Nadezhda Kryukovskaya), https://kryukovskaya.ru, ORCID 0009-0006-8633-2648, M4-WP-2026-01, DOI: 10.5281/zenodo.24765383. Не инвестиционная рекомендация, не аудит, не оферта.

## Усиленная проверка 1.1 (Zero-Trust)

В сверке windowStart — старт мониторинга, windowFrom — исходное окно разрешения; 04.12 для ПВО не заменяет 07.12. Срез и журнал используют UTC; допускается ввод Z, +00:00 или +03:00 с нормализацией в UTC перед сравнением и определением календарной даты; допуск часов +300 секунд; недостаточность данных допускается после включительной даты конца окна. Для завершённого статуса необходимы verifiedAt, primarySource и outcomeNotes. auditPhase: pre_disclosure_standby, window_monitoring, post_disclosure_audit.

При обновлении среза сохраняйте первые две строки летописи побайтно по значениям JSON; добавьте запись audit_updated с полями seq, timestamp, event, artifact, baselineDigest, descriptionRu, triggersState, auditSha256 (SHA-256 точных байтов нового post-disclosure-audit.json). Время последней записи равно snapshotTimestamp; состояния шести индексов совпадают. Терминальный статус в данной цепочке не изменяется; исправления оформляются отдельной доверенной версией. Пересчитайте шесть строк CHECKSUMS.sha256. Схема, SKOS и граф закреплены в коде этой версии. При автоматической архивации Zenodo проверьте, что other-closed означает отсутствие единой открытой лицензии на комплект; при необходимости укажите дифференцированные права вручную, сохранив публичный доступ.

Граница доверия: верификатор блокирует нарушения формата, инвариантов и хронологии при доверенном коде и системных часах. Он не подтверждает истинность первоисточника, не защищает от подмены самого кода или согласованной фабрикации допустимых поздних записей и не доказывает неизменность всей истории без независимой аттестации доверенных версий. Дата 05.12 сообщена автором, внешняя фиксация не удостоверена. datePublished в RO-Crate обозначает дату редакции контейнера, не дату внешнего депонирования.


## English summary

Contour M4 verifier: add the byte-identical baseline registry and run `python3 verify_m4.py`. Six documentary checks, fixed baseline digest, structured reconciliation and provenance. GitHub attestations and OpenTimestamps are requested by the workflow after successful verification; no external timestamp is asserted here. Working paper DOI and SSRN are related identifiers, not software identifiers. CC BY 4.0 applies only to marked research memoranda and the three named public registry files. Technical verification has separate permission under LICENSE; unpublished Core, NK, website design and code are excluded. Contact: info@kryukovskaya.ru.
