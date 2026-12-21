/*
    Helpers for conditional code generation inside macro expansions (an #ifdef can't
    appear inside a #define): a symbol defined as M3VE_Y or M3VE_N selects whether
    the arguments are kept, e.g.
      #define DEF_MPPT M3VE_Y
      M3VE_IF(DEF_MPPT)(code kept only when the MPPT flavor is enabled)
    See https://stackoverflow.com/questions/5586429/ifdef-inside-define
    Prefixed since these end up in every translation unit including the component
    (main.cpp and so YAML lambdas too).
*/
#pragma once

#define M3VE_Y(...) __VA_ARGS__
#define M3VE_N(...)
#define M3VE_IF(x) x
