// SPDX-License-Identifier: MIT
// Reuse the witness generators. No outcome of Engine::check, exactKey,
// Variations, TwinPairs, audit or Tait is used for proof acceptance.
#define main main_first_engine
#include "../cover6/cover.cpp"
#undef main
#include <tuple>
#include <cstdint>
#include <memory>
#include <climits>
#include <numeric>
#include <algorithm>

namespace replay {
using U = uint64_t;
int steps=1000000;
long long ceiling=20000;

bool advise(const State& g, Plan& plan,bool&relax){
    Solver a(g);
    a.stepLimit=steps;
    if(!(a.search() || arcs::tryPlan(a) || a.emergency()))return false;
    relax=a.relax;plan=move(a.selected);
    return true;
}
int suggest(const State&g,const Plan&p,int depth){
    Engine policy;
    return policy.pickContact(g,p,depth);
}
}

