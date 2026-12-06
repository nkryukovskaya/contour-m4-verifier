#!/usr/bin/env python3
# Проверка только чтением; стандартный Python 3, без сети и обходных флагов.
import hashlib
import json
import re
import sys
from pathlib import Path
from datetime import datetime, date, timezone, timedelta

ROOT = Path(__file__).resolve().parent
IMMUTABLE_BASELINE_SHA256 = "c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9"
CORE = ['trigger-registry.json', 'post-disclosure-audit.json', 'provenance.jsonl', 'schema.json', 'taxonomy.ttl', 'knowledge-graph.jsonld']
IDS = ['L-001', 'L-002', 'L-003-A', 'L-003-B', 'L-004', 'C-001']
STATUSES = ['pending_event', 'window_open_monitoring', 'confirmed', 'refuted', 'partially_confirmed', 'not_triggered', 'insufficient_data']
CANONICAL_WINDOWS = {'L-001': ('documentary_verification', '2026-12-07', '2026-12-29'), 'L-002': ('documentary_verification', '2026-12-07', '2026-12-29'), 'L-003-A': ('documentary_verification', '2026-12-04', '2027-01-25'), 'L-003-B': ('documentary_verification', '2026-12-04', '2027-02-12'), 'L-004': ('documentary_verification', '2026-12-04', '2026-12-31'), 'C-001': ('conditional_normative_pattern', '2026-12-29', '2027-03-31')}
PHASES = ['pre_disclosure_standby', 'window_monitoring', 'post_disclosure_audit']
ROOT_CONSTANTS = {'schemaVersion': '1.1', 'title': 'Двухконтурная сверка: до раскрытия / по факту', 'memorandumId': 'M4-WP-2026-01', 'baselineDigest': 'c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9', 'baselineVersion': '0.4.1-draft', 'baselineReference': {'file': 'trigger-registry.json', 'baselineDigest': 'c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9', 'sealedDate': '2026-12-05'}, 'ruleRu': 'Исходные условия, критерии и окна разрешения неизменны. windowStart обозначает начало мониторинга, windowFrom — начало исходного окна разрешения. insufficient_data только после окончания включительной даты windowEnd. not_triggered соответствует condition_not_met. Хэш и дата по сведениям автора не удостоверяют внешний момент депонирования.'}
CONTEXT = {'L-001': 'Сопутствующая сверка параметров крупных сделок и обеспечительного периметра; размер обеспечения не равен признанному долгу.', 'L-002': 'Сопутствующий расчёт: ориентир СЧА 11,33 млрд руб. (11 325 937 000 руб., строка 1300 при отсутствии корректировок по Приказу № 84н), цена 326,92 руб., лимит 10% по п. 5 ст. 76 ФЗ-208 на дату решения. Это не критерий разрешения L-002.', 'L-003-A': 'Сопутствующее наблюдение с 04.12.2026; БО-П13, RU000A107RZ0. Совокупный номинал двух выпусков 26,51 млрд руб.; пустые графы ПВО не доказывают отсутствие назначения.', 'L-003-B': 'Сопутствующее наблюдение с 04.12.2026; БО-П11, RU000A104JQ3; ковенанты проверяются отдельно по документам, объём оферты зависит от заявок.', 'L-004': 'Сопутствующая сверка ликвидности: строка 1250 РСБУ на 30.09.2026, 72,41 млн руб. (72 405 000 руб.); внутригрупповые потоки требуют документов. Не критерий L-004.', 'C-001': 'Сопутствующий сравнительный анализ МСФО (IFRS) 18, ст. 76 ФЗ-208 и будущей ст. 31.1 ФЗ-127; не новое условие C-001. Окно авторское, не законный срок.'}
INITIAL_EVENTS = [{'seq': 1, 'timestamp': '2026-12-05T00:00:00Z', 'event': 'baseline_registry_sealed', 'artifact': 'trigger-registry.json', 'sha256': 'c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9', 'baselineDigest': 'c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9', 'descriptionRu': 'Дата запечатывания 05.12.2026 сообщена автором. 00:00 UTC обозначает календарную дату, точный момент и внешняя метка времени не удостоверены.', 'externalTimestampVerified': False}, {'seq': 2, 'timestamp': '2026-12-06T10:00:00Z', 'event': 'audit_initialized', 'artifact': 'post-disclosure-audit.json', 'baselineDigest': 'c02baeb24c141d08f9fb0aa104bd229bab724d8046ccf701f9e8100023246fb9', 'descriptionRu': 'Инициализация двухконтурной сверки. Все шесть исходных условий в pending_event. Время стартового среза задано в UTC.', 'triggersState': {'L-001': 'pending_event', 'L-002': 'pending_event', 'L-003-A': 'pending_event', 'L-003-B': 'pending_event', 'L-004': 'pending_event', 'C-001': 'pending_event'}, 'auditSha256': '3c60e98cd9787b38cad6bfb7a537d4505eaf7c4c94a81ed678bfab2d60dae071'}]
STATIC_DIGESTS = {'schema.json': '37283732dd3817f42bcc38a62e377bb621e7eaaf7c0aeb27245a6fade0d1076d', 'taxonomy.ttl': 'fa5260667d9f0302d5da738ec74659dfd9c14e3f6295788c0a01de7e642a226a', 'knowledge-graph.jsonld': '55cc49beca764d76d6d0993c1ec6f4259dee479c570cd4a3b1fd66d2846dca49'}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def read(name):
    p = ROOT / name
    require(p.is_file() and not p.is_symlink(), 'Отсутствует обычный файл: ' + name)
    return p.read_bytes()


def text(data, name):
    require(not data.startswith(b'\xef\xbb\xbf') and b'\r' not in data and data.endswith(b'\n'), 'Нарушена кодировка/LF: ' + name)
    return data.decode('utf-8')


def forbidden_control(value, allow_lf=False):
    # Запрещаем управляющие символы C0/C1, DEL и разделители Unicode.
    return any((ord(ch) < 32 and not (allow_lf and ch == '\n'))
               or 127 <= ord(ch) <= 159 or ch in '\u2028\u2029'
               for ch in value)


def strict_lines(data, name):
    # Читаем байты напрямую: универсальная обработка переводов строк запрещена.
    require(not data.startswith(b'\xef\xbb\xbf'), 'Запрещён BOM: ' + name)
    value = data.decode('utf-8', errors='strict')
    require(not forbidden_control(value, allow_lf=True),
            'Запрещён управляющий символ или разделитель строк: ' + name)
    if value.endswith('\n'):
        value = value[:-1]
    lines = value.split('\n')
    require(all(line.strip() for line in lines), 'Пустая строка: ' + name)
    return lines


def check_log_fields(value):
    # Экранированные в JSON символы также запрещены после декодирования.
    if isinstance(value, str):
        require(not forbidden_control(value), 'Запрещён управляющий символ в поле provenance.jsonl')
    elif isinstance(value, dict):
        for k, v in value.items():
            check_log_fields(k)
            check_log_fields(v)
    elif isinstance(value, list):
        for item in value:
            check_log_fields(item)


def reject_duplicate_keys(pairs):
    out = {}
    for key, value in pairs:
        require(key not in out, 'Повтор ключа JSON: ' + key)
        out[key] = value
    return out


def invalid(value):
    raise ValueError('Недопустимое значение JSON: ' + value)


def parse(s):
    return json.loads(s, object_pairs_hook=reject_duplicate_keys, parse_constant=invalid)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def exact(a, b):
    # Строгое сравнение JSON: bool не равен числу, int не равен float.
    return json.dumps(a, sort_keys=True, ensure_ascii=False, allow_nan=False) == json.dumps(b, sort_keys=True, ensure_ascii=False, allow_nan=False)


def keys(obj, expected, label):
    require(type(obj) is dict and set(obj) == set(expected), 'Неверный состав полей: ' + label)


def utc(s, now):
    require(type(s) is str and re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(\.[0-9]{1,6})?(Z|\+00:00|\+03:00)', s), 'Некорректный ISO-8601 timestamp: требуется Z, +00:00 или +03:00')
    d = datetime.fromisoformat(s.replace('Z', '+00:00'))
    require(d.tzinfo is not None and d.utcoffset() in (timedelta(0), timedelta(hours=3)), 'Требуется явное смещение UTC/MSK')
    d = d.astimezone(timezone.utc)
    require(d <= now + timedelta(seconds=300), 'Future-dated timestamp rejected')
    return d


def status_at(status, key, moment, original_start, original_end, allowed):
    require(type(status) is str and status in STATUSES, 'Недопустимый статус: ' + key)
    _, start, end = CANONICAL_WINDOWS[key]
    current = moment.date()
    if status != 'pending_event':
        require(current >= date.fromisoformat(start), 'Окно мониторинга не открыто: ' + key)
    if status == 'window_open_monitoring':
        require(current <= date.fromisoformat(end), 'Окно мониторинга завершено: ' + key)
    if status not in STATUSES[:2]:
        criterion = 'condition_not_met' if status == 'not_triggered' else status
        require(criterion in allowed, 'Нет исходного критерия: ' + key + '/' + status)
        require(current >= date.fromisoformat(original_start), 'Исходное окно разрешения не открыто: ' + key)
    if status == 'insufficient_data':
        require(current > date.fromisoformat(original_end), 'Досрочный insufficient_data: ' + key)


def verify():
    now_utc = datetime.now(timezone.utc)
    raw = {n: read(n) for n in CORE}
    require(sha(raw[CORE[0]]) == IMMUTABLE_BASELINE_SHA256, 'Эталонный SHA-256 не совпадает')
    print('Замок 1: исходный реестр SHA-256 совпадает.')
    lines = strict_lines(read('CHECKSUMS.sha256'), 'CHECKSUMS.sha256')
    require(len(lines) == 6, 'В манифесте должно быть ровно 6 строк')
    for line, name in zip(lines, CORE):
        match = re.fullmatch(r'([0-9a-f]{64})  (.+)', line)
        require(match and match[2] == name, 'Неверная запись манифеста: ' + name)
        if name == CORE[0]:
            require(match[1] == IMMUTABLE_BASELINE_SHA256, 'Подмена эталона в манифесте')
        require(sha(raw[name]) == match[1], 'Хэш не совпадает: ' + name)
    for n, digest in STATIC_DIGESTS.items():
        require(sha(raw[n]) == digest, 'Изменён статический артефакт версии: ' + n)
    baseline = parse(raw[CORE[0]].decode('utf-8'))
    audit = parse(text(raw[CORE[1]], CORE[1]))
    schema = parse(text(raw['schema.json'], 'schema.json'))
    graph = parse(text(raw['knowledge-graph.jsonld'], 'knowledge-graph.jsonld'))
    text(raw['taxonomy.ttl'], 'taxonomy.ttl')
    for n in ('.zenodo.json', 'codemeta.json', 'mcp.json', 'ro-crate-metadata.json'):
        require(type(parse(text(read(n), n))) is dict, 'Некорректный JSON: ' + n)
    keys(audit, set(ROOT_CONSTANTS) | {'snapshotTimestamp', 'auditPhase', 'entries'}, 'аудит')
    for k,v in ROOT_CONSTANTS.items():
        require(exact(audit[k],v), 'Изменена корневая константа: ' + k)
    snapshot = utc(audit['snapshotTimestamp'], now_utc)
    require(audit['auditPhase'] in PHASES, 'Неизвестная фаза аудита')
    entries = audit['entries']; originals = baseline['entries']
    require(type(entries) is list and len(entries)==6 and all(type(e) is dict for e in entries), 'Неверная структура шести записей')
    require([e.get('id') for e in entries] == IDS and [e['id'] for e in originals] == IDS, 'Состав или порядок индексов изменён')
    states = {}; verified = {}; by_id = {}
    for e, orig in zip(entries, originals):
        key = orig['id']; by_id[key] = orig
        static = {k:v for k,v in orig.items() if k not in ('status','outcomeDate','resolvedAt','outcomeNotes','outcomeSourceUrl')}
        cat, start, end = CANONICAL_WINDOWS[key]
        static.update(category=cat,windowStart=start,windowEnd=end,monitoringFrom=start,baselineDigest=IMMUTABLE_BASELINE_SHA256,contextRu=CONTEXT[key])
        keys(e,set(static)|{'status','verifiedAt','primarySource','outcomeNotes'},key)
        for k,v in static.items():
            require(exact(e[k],v), 'Изменено исходное условие или константа: '+key+'/'+k)
        status = e['status']; states[key]=status
        status_at(status,key,snapshot,orig['windowFrom'],orig['windowTo'],orig['resolutionCriteria'])
        if status in STATUSES[:2]:
            require(all(e[k] is None for k in ('verifiedAt','primarySource','outcomeNotes')), 'Итоги у незавершённой записи: '+key)
        else:
            t = utc(e['verifiedAt'],now_utc); verified[key]=t
            require(date.fromisoformat(start) <= t.date() and t <= snapshot,
                    'Неверное время результата: '+key)
            if status != 'insufficient_data':
                require(t.date() <= date.fromisoformat(end),
                        'verifiedAt позже windowEnd: '+key)
            # insufficient_data разрешается только после всей включительной
            # даты конца исходного окна; это проверяет status_at ниже.
            status_at(status,key,t,orig['windowFrom'],orig['windowTo'],orig['resolutionCriteria'])
            require(type(e['primarySource']) is str and len(e['primarySource'].strip())>=8, 'Нет первоисточника: '+key)
            require(type(e['outcomeNotes']) is str and e['outcomeNotes'].strip(), 'Нет обоснования: '+key)
    if audit['auditPhase']=='pre_disclosure_standby':
        require(all(s=='pending_event' for s in states.values()), 'Фаза ожидания несовместима со статусами')
    log = [parse(line) for line in strict_lines(raw['provenance.jsonl'], 'provenance.jsonl')]
    check_log_fields(log)
    require(len(log)>=2 and all(type(e) is dict for e in log), 'Неверная структура JSONL')
    require(exact(log[:2], INITIAL_EVENTS), 'Изменено начало летописи')
    previous_time=None; previous_state=None
    for i, event in enumerate(log,1):
        require(type(event.get('seq')) is int and event['seq']==i, 'Нарушена последовательность seq')
        t=utc(event['timestamp'],now_utc)
        require(previous_time is None or t>=previous_time, 'Нарушена хронология журнала')
        require(t<=snapshot, 'Запись журнала позже среза')
        previous_time=t
        if i==1: continue
        keys(event,INITIAL_EVENTS[1], 'запись журнала '+str(i))
        require(event['event']==('audit_initialized' if i==2 else 'audit_updated') and event['artifact']=='post-disclosure-audit.json' and event['baselineDigest']==IMMUTABLE_BASELINE_SHA256, 'Неверное событие журнала')
        require(type(event['descriptionRu']) is str and event['descriptionRu'].strip(), 'Нет описания события')
        require(type(event['auditSha256']) is str and re.fullmatch(r'[0-9a-f]{64}',event['auditSha256']), 'Неверный хэш среза в журнале')
        st=event['triggersState'];keys(st,IDS,'triggersState')
        for key in IDS:
            orig=by_id[key];s=st[key]
            status_at(s,key,t,orig['windowFrom'],orig['windowTo'],orig['resolutionCriteria'])
            if previous_state is not None:
                before=previous_state[key]
                require(not (before not in STATUSES[:2] and s!=before), 'Переписан терминальный статус: '+key)
                require(not (before=='window_open_monitoring' and s=='pending_event'), 'Обратный переход статуса: '+key)
                if before!=s and s not in STATUSES[:2]:
                    require(key in verified and previous_event_time <= verified[key] <= t, 'Результат не согласован с летописью: '+key)
        previous_state=st;previous_event_time=t
    require(exact(previous_state,states), 'Рассинхронизация статусов журнала и сверки')
    require(previous_time==snapshot, 'Последнее время журнала не совпадает со срезом')
    require(log[-1]['auditSha256']==sha(raw[CORE[1]]), 'Хэш аудита в летописи не совпадает')
    require(schema.get('$schema')=='https://json-schema.org/draft/2020-12/schema' and type(graph.get('@graph')) is list and graph['@graph'], 'Неверная схема или граф')
    print('Замок 2: шесть хэшей, инварианты, JSON/JSONL и хронология проверены.')
    print('[PASS] Целостность и структура. Истинность фактов и внешняя дата не удостоверяются.')


if __name__ == '__main__':
    try:
        require(len(sys.argv)==1,'Параметры командной строки не поддерживаются')
        verify()
    except (OSError, ValueError, TypeError, KeyError, AttributeError, OverflowError, RecursionError) as exc:
        print('[FAIL] '+str(exc),file=sys.stderr)
        sys.exit(1)
