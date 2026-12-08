#include "stdrot_api.h"
#include <raylib.h>

static StdrotValue mouse_x(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    return (StdrotValue){
        .type = STDROT_INT,
        .val = {.i = GetMouseX()}
    };
}

static StdrotValue mouse_y(StdrotValue *args, int argc)
{
    (void)args;
    (void)argc;

    return (StdrotValue){
        .type = STDROT_INT,
        .val = {.i = GetMouseY()}
    };
}

static StdrotValue mouse_pressed(StdrotValue *args, int argc)
{
    (void)argc;

    return (StdrotValue){
        .type = STDROT_BOOL,
        .val = {.b = IsMouseButtonPressed(args[0].val.i)}
    };
}

static StdrotValue mouse_down(StdrotValue *args, int argc)
{
    (void)argc;

    return (StdrotValue){
        .type = STDROT_BOOL,
        .val = {.b = IsMouseButtonDown(args[0].val.i)}
    };
}

#define RET_INT ((StdrotParam){STDROT_INT, NULL, 0})
#define RET_BOOL ((StdrotParam){STDROT_BOOL, NULL, 0})

static const StdrotParam mouse_button[] = {
    {STDROT_INT, NULL, 0}
};

STDROT_EXPORT_SIG(
    "sigma_mouse_x",
    mouse_x,
    RET_INT,
    NULL, 0, 0, false
);

STDROT_EXPORT_SIG(
    "sigma_mouse_y",
    mouse_y,
    RET_INT,
    NULL, 0, 0, false
);

STDROT_EXPORT_SIG(
    "sigma_mouse_pressed",
    mouse_pressed,
    RET_BOOL,
    mouse_button, 1, 1, false
);

STDROT_EXPORT_SIG(
    "sigma_mouse_down",
    mouse_down,
    RET_BOOL,
    mouse_button, 1, 1, false
);
