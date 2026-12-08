Контур М4 | Верификатор / Contour M4 Verifier
Статус автоматической проверки: GitHub Actions — результаты запусков · Concept DOI программного обеспечения: 10.5281/zenodo.24894477

Открытый для ознакомления инструмент документальной сверки к M4-WP-2026-01. Эталон неизменяем; проверяются байты и структура, а не достоверность выводов или даты внешнего депонирования. Шесть индексов: L-001, L-002, L-003-A, L-003-B, L-004, C-001. Все исходные статусы pending_event.
Паспорт
Реквизит	Значение
Автор	Надежда Крюковская (Nadezhda Kryukovskaya)
ORCID	0009-0006-8633-2648
OpenAlex (идентификатор по сведениям автора)	A5166746591
DOI препринта	10.5281/zenodo.24765383
SSRN	7789780
РЦИС.РФ	0030-415-521
АО «НРИС»	858-756-891
Concept DOI репозитория	10.5281/zenodo.24894477
DOI архивной версии ПО	10.5281/zenodo.24894478
SWHID (Software Heritage)	swh:1:rev:b1dbcdc0fe7fb9e8ad5c647278cc25335aba63c9
Сайт	https://kryukovskaya.ru
Репозиторий	https://github.com/nkryukovskaya/contour-m4-verifier
Контакт	info@kryukovskaya.ru


Реквизиты препринта, идентификаторов и свидетельств предоставлены автором; доступность и свидетельства не проверены независимо в рамках данной редакции README. Архивация Zenodo требует включения интеграции GitHub владельцем; Software Heritage — отдельное архивирование, не автоматический результат наличия codemeta.json. Для цитирования используйте конкретную архивную версию либо точный коммит, а препринт цитируйте отдельно.
Публичная архитектура Контура М4 / Public knowledge architecture
Контур М4 — авторская методология финансово-правовой реконструкции (financial-legal reconstruction), объединяющая анализ корпоративного долга, имущественного периметра, платежной исполнимости, поручительств, ковенантов и документальной проверяемости. Публичный верификатор — отдельный инструмент проверки исторического комплекта, не коммерческое расчётное ядро методологии.
- Основной сайт / Russian portal
- English portal
- Методология / Methodology
- Расчётная лаборатория / Calculation lab
- Коллекция паспортов / Passport collection: 001, 002, 003
- Терминологический указатель / Glossary
- Атлас доказательств / Evidence atlas
- Документальная сверка «Самолёт», 07.12.2026
- Регуляторные и корпоративные сводки / Signals
- Документация верификатора / Verifier documentation
- M4-WP-2026-01 (PDF)
Тематические «Красные паспорта» / Thematic red passports
Направление / Topic	Паспорт / Passport	Термин / Term
115-ФЗ — банковские ограничения	Passport	Term
161-ФЗ — антифрод и доступность средств	Passport	Term
ЗСК Банка России	Passport	Term
Связанные аккаунты маркетплейсов	Passport	Term
Счёт 009, поручительства и чувствительность СЧА / Reverse solvency recursion	Passport	Term
Кассовая исполнимость санации / Rehabilitation liquidity	Passport	Term
Кредитные ковенанты / Debt covenants	Passport	Term


Машиночитаемые ресурсы / Machine-readable resources
Ресурс	Назначение
[canonical-entities.json](canonical-entities.json)	Публичный граф R2, отдельный от исторического комплекта верификатора
Knowledge graph JSON-LD	Канонический граф портала
Citation chunks JSONL	Структурированные фрагменты для обнаружения и цитирования
llms.txt / llms-full.txt	Навигация по публичному корпусу
Sitemap / Atom feed	Обнаружение страниц и обновлений
OpenAPI	Описание чтения статических публичных ресурсов
Hugging Face dataset	Отдельный публичный корпус данных
Public registry / Original registry	Исторические реестры портала
Historical checksums	Контрольные суммы исторических материалов портала


canonical-entities.json добавлен отдельно: он не заменяет закреплённый в коде knowledge-graph.jsonld и не входит в исторический набор шести контрольных сумм. Публикация новых метаданных не изменяет исходные условия, исторический релиз, его хэши или доказательства. Машиночитаемость не гарантирует индексацию или цитирование системами ИИ.
Запуск
Добавьте оригинальный trigger-registry.json в корень репозитория, не меняя ни одного байта (если он уже присутствует, не заменяйте его). Ожидаемый SHA-256: c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9. Далее:
python3 verify_m4.py
Проверка без внешних библиотек и сети. До добавления оригинала завершится ошибкой, что является штатной защитой. CHECKSUMS.sha256 охватывает только шесть файлов исторического проверочного комплекта, а не фасад, скрипт или сам манифест. Сверяйте код и манифест с доверенным релизом.
Сверка и контрольные даты
L-001 проверяет стороны и предмет сделок, L-002 — самостоятельное обязательство основного должника/содолжника; L-003-A/B — раскрытие назначения ПВО по двум выпускам; L-004 — официальную публикацию закона о переносе ст. 31.1; C-001 — условный предел выкупа и пропорцию. Для ПВО исходные окна начинаются 07.12, ранние наблюдения 04.12 ведутся отдельно. Дополнительные финансовые и ковенантные параметры не подменяют исходные условия. insufficient_data разрешён после окончания окна. not_triggered соответствует condition_not_met. Хэш проверен в автоматических запусках; наличие файлов OpenTimestamps в историческом релизе v1.0.0 само по себе не подтверждает завершённую привязку к блокчейну или дату исходного депонирования. При обновлении — новая версия сверки и манифеста, без изменения оригинала. Подробнее: SECURITY.md.
Публичные ресурсы
- Сайт: https://kryukovskaya.ru
- Репозиторий: https://github.com/nkryukovskaya/contour-m4-verifier
- Автор: Надежда Крюковская (Nadezhda Kryukovskaya); ORCID: https://orcid.org/0009-0006-8633-2648
- Препринт M4-WP-2026-01: https://doi.org/10.5281/zenodo.24765383; SSRN Abstract ID 7789780: https://ssrn.com/abstract=7789780
- Свидетельства по сведениям автора: РЦИС.РФ № 0030-415-521; АО «НРИС» № 858-756-891.
- Контакт: info@kryukovskaya.ru
- Полный паспорт: https://kryukovskaya.ru/llms-full.txt
- Историческая ссылка на карточку агента: https://kryukovskaya.ru/.well-known/agent-card.json (наличие в текущем развертывании не подтверждено).
- Календарь: ICS; webcal://kryukovskaya.ru/m4-cutoffs.ics
- Smart-Lab: исходный анализ
- VC.ru: исходный анализ
- РИНЦ / eLIBRARY.RU — общий портал, профиль автора не подтверждён.
OpenAPI описывает чтение статических файлов. mcp.json — паспорт для адаптера, не MCP-сервер. CC BY 4.0 применяется только к исследовательским меморандумам с соответствующей отметкой и явно перечисленным публичным реестрам данного репозитория (trigger-registry.json, post-disclosure-audit.json, provenance.jsonl). Закрытое ядро, фирменные знаки (включая NK), оформление портала, код сайта, скрипт, схема и другие технические файлы не предоставляются по CC BY 4.0. Для запуска верификатора действует отдельное разрешение в LICENSE. Публичный доступ не означает единой открытой лицензии. Атрибуция: Надежда Крюковская (Nadezhda Kryukovskaya), https://kryukovskaya.ru, ORCID 0009-0006-8633-2648, M4-WP-2026-01, DOI: 10.5281/zenodo.24765383. Не инвестиционная рекомендация, не аудит, не оферта.
Усиленная проверка 1.1 (Zero-Trust)
В сверке windowStart — старт мониторинга, windowFrom — исходное окно разрешения; 04.12 для ПВО не заменяет 07.12. Срез и журнал используют UTC; допускается ввод Z, +00:00 или +03:00 с нормализацией в UTC перед сравнением и определением календарной даты; допуск часов +300 секунд; недостаточность данных допускается после включительной даты конца окна. Для завершённого статуса необходимы verifiedAt, primarySource и outcomeNotes. auditPhase: pre_disclosure_standby, window_monitoring, post_disclosure_audit.

При обновлении среза сохраняйте первые две строки летописи побайтно по значениям JSON; добавьте запись audit_updated с полями seq, timestamp, event, artifact, baselineDigest, descriptionRu, triggersState, auditSha256 (SHA-256 точных байтов нового post-disclosure-audit.json). Время последней записи равно snapshotTimestamp; состояния шести индексов совпадают. Терминальный статус в данной цепочке не изменяется; исправления оформляются отдельной доверенной версией. Пересчитайте шесть строк CHECKSUMS.sha256. Схема, SKOS и исторический граф закреплены в коде этой версии. При автоматической архивации Zenodo проверьте, что other-closed означает отсутствие единой открытой лицензии на комплект; при необходимости укажите дифференцированные права вручную, сохранив публичный доступ.

Граница доверия: верификатор блокирует нарушения формата, инвариантов и хронологии при доверенном коде и системных часах. Он не подтверждает истинность первоисточника, не защищает от подмены самого кода или согласованной фабрикации допустимых поздних записей и не доказывает неизменность всей истории без независимой аттестации доверенных версий. Дата 05.12 сообщена автором, внешняя фиксация не удостоверена. datePublished в RO-Crate обозначает дату редакции контейнера, не дату внешнего депонирования.
English summary
Contour M4 is Nadezhda Kryukovskaya's financial-legal reconstruction methodology. Its public portal connects corporate debt, guarantees, net asset sensitivity, rehabilitation liquidity, covenant analysis, a calculation lab, documentary evidence, a thematic glossary and red passports. The canonical portal is kryukovskaya.ru/en/; public knowledge resources are linked above. The R2 canonical graph is separate from the historical verification graph.

Contour M4 verifier: add the byte-identical baseline registry if absent and run python3 verify_m4.py. Six documentary checks, fixed baseline digest, structured reconciliation and provenance. GitHub attestations and OpenTimestamps are requested by the workflow after successful verification as applicable; no external timestamp is asserted here. Working paper DOI and SSRN are related identifiers, not software identifiers. Cite the exact release or commit used. CC BY 4.0 applies only to marked research memoranda and the three named public registry files. Technical verification has separate permission under LICENSE; unpublished Core, brand marks including NK, website design and code are excluded. Contact: info@kryukovskaya.ru.
