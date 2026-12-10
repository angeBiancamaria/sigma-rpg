#ifndef SIGMA_SETTINGS_H
#define SIGMA_SETTINGS_H

#include <stdio.h>
#include <string.h>
#include <ctype.h>
#include <errno.h>

#define SETTINGS_COUNT 11
#define SETTINGS_FILE "settings.json"
#define SETTINGS_TEMP "settings.json.tmp"

static const int settings_defaults[SETTINGS_COUNT] = {
    80, 60, 80,
    0,
    81, 87, 69, 82, 84, 89,
    0};

static int settings_values[SETTINGS_COUNT];

static int settings_dirty = 0;
static double settings_due = 0.0;

static int settings_valid_key(int key)
{
    return (key >= 65 && key <= 90) ||
           (key >= 48 && key <= 57) ||
           key == 32 ||
           key == 44 ||
           key == 59;
}

static int settings_valid_value(int index, int value)
{
    if (index >= 0 && index <= 2)
        return value >= 0 && value <= 100;

    if (index == 3 || index == 10)
        return value == 0 || value == 1;

    if (index >= 4 && index <= 9)
        return settings_valid_key(value);

    return 0;
}

static int settings_valid_all(const int *values)
{
    for (int i = 0; i < SETTINGS_COUNT; i++)
    {
        if (!settings_valid_value(i, values[i]))
            return 0;
    }

    for (int i = 4; i <= 9; i++)
    {
        for (int j = i + 1; j <= 9; j++)
        {
            if (values[i] == values[j])
                return 0;
        }
    }

    return 1;
}

static void settings_reset(void)
{
    memcpy(
        settings_values,
        settings_defaults,
        sizeof(settings_values));

    settings_dirty = 0;
    settings_due = 0.0;
}

static void settings_changed(void)
{
    settings_dirty = 1;
    settings_due = GetTime() + 0.5;
}

static int settings_read_file(void)
{
    settings_reset();

    FILE *file = fopen(SETTINGS_FILE, "r");

    if (!file)
    {
        if (errno == ENOENT)
        {
            settings_changed();

            TraceLog(
                LOG_INFO,
                "SIGMA SETTINGS: Using defaults");
        }
        else
        {
            TraceLog(
                LOG_WARNING,
                "SIGMA SETTINGS: Cannot open settings");
        }

        return 0;
    }

    char buffer[2048];

    size_t length = fread(
        buffer,
        1,
        sizeof(buffer) - 1,
        file);

    int failed = ferror(file);
    int complete = feof(file);

    fclose(file);

    if (failed || !complete)
        return 0;

    buffer[length] = '\0';

    int values[SETTINGS_COUNT] = {0};
    int consumed = -1;

    int count = sscanf(
        buffer,
        " { "
        "\"masterVolume\" : %3d , "
        "\"musicVolume\" : %3d , "
        "\"sfxVolume\" : %3d , "
        "\"keyboardLayout\" : %3d , "
        "\"attack0\" : %3d , "
        "\"attack1\" : %3d , "
        "\"attack2\" : %3d , "
        "\"attack3\" : %3d , "
        "\"attack4\" : %3d , "
        "\"attack5\" : %3d , "
        "\"fullscreen\" : %3d "
        " } %n",
        &values[0],
        &values[1],
        &values[2],
        &values[3],
        &values[4],
        &values[5],
        &values[6],
        &values[7],
        &values[8],
        &values[9],
        &values[10],
        &consumed);

    if (
        count != SETTINGS_COUNT ||
        consumed < 0 ||
        consumed != (int)length ||
        !settings_valid_all(values))
    {
        TraceLog(
            LOG_WARNING,
            "SIGMA SETTINGS: Invalid file, using defaults");

        return 0;
    }

    memcpy(
        settings_values,
        values,
        sizeof(settings_values));

    TraceLog(
        LOG_INFO,
        "SIGMA SETTINGS: Loaded successfully");

    return 1;
}

static int settings_write_file(void)
{
    if (!settings_dirty)
        return 1;

    if (!settings_valid_all(settings_values))
        return 0;

    FILE *file = fopen(SETTINGS_TEMP, "w");

    if (!file)
        return 0;

    int result = fprintf(
        file,
        "{\n"
        "    \"masterVolume\": %d,\n"
        "    \"musicVolume\": %d,\n"
        "    \"sfxVolume\": %d,\n"
        "    \"keyboardLayout\": %d,\n"
        "    \"attack0\": %d,\n"
        "    \"attack1\": %d,\n"
        "    \"attack2\": %d,\n"
        "    \"attack3\": %d,\n"
        "    \"attack4\": %d,\n"
        "    \"attack5\": %d,\n"
        "    \"fullscreen\": %d\n"
        "}\n",
        settings_values[0],
        settings_values[1],
        settings_values[2],
        settings_values[3],
        settings_values[4],
        settings_values[5],
        settings_values[6],
        settings_values[7],
        settings_values[8],
        settings_values[9],
        settings_values[10]);

    int close_result = fclose(file);

    if (result < 0 || close_result != 0)
    {
        remove(SETTINGS_TEMP);
        return 0;
    }

    if (rename(SETTINGS_TEMP, SETTINGS_FILE) != 0)
    {
        remove(SETTINGS_TEMP);

        TraceLog(
            LOG_WARNING,
            "SIGMA SETTINGS: Save failed");

        return 0;
    }

    settings_dirty = 0;

    TraceLog(
        LOG_INFO,
        "SIGMA SETTINGS: Saved successfully");

    return 1;
}

static StdrotValue settings_load(
    StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    return int_value(settings_read_file());
}

static StdrotValue settings_get(
    StdrotValue *args, int argc)
{
    (void)argc;

    int index = args[0].val.i;

    if (index < 0 || index >= SETTINGS_COUNT)
        return int_value(-1);

    return int_value(settings_values[index]);
}

static StdrotValue settings_set(
    StdrotValue *args, int argc)
{
    (void)argc;

    int index = args[0].val.i;
    int value = args[1].val.i;

    if (!settings_valid_value(index, value))
        return int_value(0);

    if (settings_values[index] != value)
    {
        settings_values[index] = value;

        settings_changed();
    }

    return int_value(1);
}

static StdrotValue settings_tick(
    StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    if (
        settings_dirty &&
        GetTime() >= settings_due)
    {
        if (!settings_write_file())
        {
            settings_due = GetTime() + 2.0;
            return int_value(0);
        }
    }

    return int_value(1);
}

static StdrotValue settings_flush(
    StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    return int_value(settings_write_file());
}

static const StdrotParam settings_index_param[] = {
    {STDROT_INT, NULL, 0}};

static const StdrotParam settings_set_params[] = {
    {STDROT_INT, NULL, 0},
    {STDROT_INT, NULL, 0}};

STDROT_EXPORT_SIG(
    "sigma_settings_load",
    settings_load,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_settings_get",
    settings_get,
    RET_INT,
    settings_index_param, 1, 1, false);

STDROT_EXPORT_SIG(
    "sigma_settings_set",
    settings_set,
    RET_INT,
    settings_set_params, 2, 2, false);

STDROT_EXPORT_SIG(
    "sigma_settings_tick",
    settings_tick,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_settings_flush",
    settings_flush,
    RET_INT,
    NULL, 0, 0, false);

#endif
