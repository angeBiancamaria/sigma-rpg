#include "stdrot_api.h"
#include <raylib.h>

#define GAME_WIDTH 1280
#define GAME_HEIGHT 720

static RenderTexture2D target = {0};
static int view_ready = 0;

static StdrotValue int_value(int value)
{
    return (StdrotValue){
        .type = STDROT_INT,
        .val = {.i = value}};
}

static Rectangle viewport(void)
{
    float width = (float)GetScreenWidth();
    float height = (float)GetScreenHeight();

    float sx = width / GAME_WIDTH;
    float sy = height / GAME_HEIGHT;

    float scale = sx < sy ? sx : sy;

    return (Rectangle){
        (width - GAME_WIDTH * scale) / 2.0f,
        (height - GAME_HEIGHT * scale) / 2.0f,
        GAME_WIDTH * scale,
        GAME_HEIGHT * scale};
}

static Vector2 virtual_mouse(void)
{
    Vector2 mouse = GetMousePosition();

    if (!view_ready)
        return mouse;

    Rectangle area = viewport();

    if (area.width <= 0 || area.height <= 0)
        return (Vector2){-1, -1};

    if (!CheckCollisionPointRec(mouse, area))
        return (Vector2){-1, -1};

    return (Vector2){
        (mouse.x - area.x) * GAME_WIDTH / area.width,
        (mouse.y - area.y) * GAME_HEIGHT / area.height};
}

static StdrotValue mouse_x(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    return int_value((int)virtual_mouse().x);
}

static StdrotValue mouse_y(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    return int_value((int)virtual_mouse().y);
}

static StdrotValue mouse_pressed(StdrotValue *args, int argc)
{
    (void)argc;

    return (StdrotValue){
        .type = STDROT_BOOL,
        .val = {.b = IsMouseButtonPressed(args[0].val.i)}};
}

static StdrotValue mouse_down(StdrotValue *args, int argc)
{
    (void)argc;

    return (StdrotValue){
        .type = STDROT_BOOL,
        .val = {.b = IsMouseButtonDown(args[0].val.i)}};
}

static StdrotValue view_init(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    if (!view_ready)
    {
        target = LoadRenderTexture(GAME_WIDTH, GAME_HEIGHT);

        if (target.id != 0 && target.texture.id != 0)
        {
            SetTextureFilter(
                target.texture,
                TEXTURE_FILTER_POINT);

            view_ready = 1;
        }
    }

    return int_value(view_ready);
}

static StdrotValue view_begin(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    if (view_ready)
        BeginTextureMode(target);
    else
        BeginDrawing();

    return int_value(1);
}

static StdrotValue view_end(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    if (view_ready)
    {
        EndTextureMode();

        BeginDrawing();

        ClearBackground(BLACK);

        DrawTexturePro(
            target.texture,
            (Rectangle){
                0, 0,
                GAME_WIDTH,
                -GAME_HEIGHT},
            viewport(),
            (Vector2){0, 0},
            0.0f,
            WHITE);
    }

    EndDrawing();

    return int_value(1);
}

static StdrotValue view_toggle(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    if (!view_ready)
        return int_value(0);

    ToggleBorderlessWindowed();

    return int_value(
        IsWindowState(FLAG_BORDERLESS_WINDOWED_MODE));
}

static StdrotValue view_close(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    if (target.id != 0)
    {
        UnloadRenderTexture(target);

        target = (RenderTexture2D){0};
    }

    view_ready = 0;

    return int_value(0);
}

#define RET_INT ((StdrotParam){STDROT_INT, NULL, 0})
#define RET_BOOL ((StdrotParam){STDROT_BOOL, NULL, 0})

static const StdrotParam mouse_button[] = {
    {STDROT_INT, NULL, 0}};

STDROT_EXPORT_SIG(
    "sigma_mouse_x",
    mouse_x,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_mouse_y",
    mouse_y,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_mouse_pressed",
    mouse_pressed,
    RET_BOOL,
    mouse_button, 1, 1, false);

STDROT_EXPORT_SIG(
    "sigma_mouse_down",
    mouse_down,
    RET_BOOL,
    mouse_button, 1, 1, false);

STDROT_EXPORT_SIG(
    "sigma_view_init",
    view_init,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_view_begin",
    view_begin,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_view_end",
    view_end,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_view_toggle",
    view_toggle,
    RET_INT,
    NULL, 0, 0, false);

STDROT_EXPORT_SIG(
    "sigma_view_close",
    view_close,
    RET_INT,
    NULL, 0, 0, false);

#include "sigma_settings.h"
