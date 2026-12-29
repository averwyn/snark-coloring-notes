// SPDX-License-Identifier: MIT
// Independent layout and root audit. No code or data from the generator
// are used except the actual list of representatives being checked.
// Compile with g++ -O3 -std=c++20 check_layouts.cpp -o check_layouts
// and run ./check_layouts layouts.txt
#include <algorithm>
#include <array>
#include <bit>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <map>
#include <set>
#include <sstream>
#include <stdexcept>
#include <string>
#include <utility>
#include <vector>

namespace {
using std::string;
using std::vector;
using W = std::uint32_t;
using Count = std::uint64_t;
using Row = std::array<W, 8>;
using Perm = std::array<int, 10>;
using Cross = std::vector<std::pair<int,int>>;
constexpr W limit = W{1} << 20;
constexpr W right = 0xF0000u;
constexpr W twos = 0xAAAAAu;
constexpr unsigned all = (1u<<10)-1;
void check(bool ok, const char *why) {
    if (!ok) throw std::runtime_error(why);
}

// A word is its vector of multiplicities in base 4. Each digit is 0,1,2.
// Capacity is checked before addition or subtraction, so neither carries
// nor borrows between digits are possible.  slots maps 0,1,2 to 00,01,11.
constexpr W unit(int i) { return W{1} << (2*i); }
constexpr W digit(W w, int i) { return (w >> (2*i)) & 3u; }
constexpr W slots(W w) { return w | ((w & twos)>>1); }
int length(W w) { return std::popcount(slots(w)); }
W order(W w) { return W(length(w))*limit + w; }
W expand(unsigned d) {
    W r=0;
    for(int i=0;i<10;++i) if((d>>i)&1u) r |= 3u*unit(i);
    return r;
}
int uncut_loss(unsigned d) {
    return std::popcount((d^(d>>1)) & 0x155u);
}
int crossing_loss(const Cross &e, unsigned d) {
    int v=0;
    for(auto [i,j]:e) v += ((d>>i)^(d>>j))&1u;
    return v;
}
bool allowed_word(W w) {
    int t=length(w), r=length(w&right);
    return t>=2 && (t-2*r)%3==0 && (t!=3 || !(w&twos));
}
int free_bit(W w) {
    if(length(w)<=2) return 0;
    if(length(w)>3) return 1;
    for(int i=0;i<10;i+=2) if(digit(w,i) && digit(w,i+1)) return 1;
    return 0;
}

string name(Cross e) {
    if(e.empty()) return "-";
    std::sort(e.begin(),e.end());
    string s;
    for(auto [a,b]:e) { s.push_back(char('0'+a)); s.push_back(char('0'+b)); }
    return s;
}
Cross transform(Cross e, const Perm &p) {
    for(auto &[a,b]:e) { a=p[a]; b=p[b]; }
    std::sort(e.begin(),e.end());
    return e;
}
Row transform(const Row &r, const Perm &p) {
    Row out{};
    for(unsigned k=0;k<r.size();++k) if(r[k]) {
        for(int i=0;i<10;++i) out[k] |= digit(r[k],i)*unit(p[i]);
    }
    std::sort(out.begin(),out.end());
    return out;
}
vector<Perm> group() {
    vector<Perm> permutations;
    std::array<int,4> left{0,1,2,3};
    do {
        for(int swap=0;swap<32;++swap) {
            Perm p{};
            for(int i=0;i<10;++i) {
                int target=i<8 ? left[i/2] : 4;
                p[i]=2*target+((i%2)^((swap>>(i/2))&1));
            }
            permutations.push_back(p);
        }
    } while(std::next_permutation(left.begin(),left.end()));
    check(std::set<Perm>(permutations.begin(),permutations.end()).size()==768,
          "incorrect pair group");
    return permutations;
}
std::map<string,Cross> crossings(const vector<Perm> &perms) {
    // For each of 8,9 choose no neighbor in D or one in 0..7.
    std::map<string,Cross> result;
    int n=0;
    for(int x=-1;x<8;++x) for(int y=-1;y<8;++y) {
        if(x>=0 && x==y) continue;
        ++n;
        Cross e;
        if(x>=0) e.emplace_back(x,8);
        if(y>=0) e.emplace_back(y,9);
        Cross rep=e;
        std::sort(rep.begin(),rep.end());
        for(const auto &p:perms) rep=std::min(rep,transform(e,p));
        result.emplace(name(rep),rep);
    }
    check(n==73 && result.size()==4,"incorrect crossing representatives");
    return result;
}

struct Family {
    Cross e;
    W capacity=twos;
    std::array<W,1024> mask{};
    std::array<int,1024> minimum{};
    explicit Family(const Cross &cross):e(cross) {
        for(auto [i,j]:e) capacity-=unit(i)+unit(j);
        for(unsigned d=0;d<=all;++d) {
            mask[d]=expand(d)&slots(capacity);
            int m=uncut_loss(d);
            minimum[d]=std::max(m,2-m)-crossing_loss(e,d);
        }
    }
    bool permitted_two(W w) const {
        if(length(w)!=2) return true;
        for(auto [i,j]:e) {
            if(digit(w,i) && (digit(w,j)||digit(w,j^1))) return true;
            if(digit(w,i^1) && digit(w,j)) return true;
        }
        return false;
    }
    // On a supplied representative, fix D, minimize independently at
    // every word. Constant choices on D need no test since t >= 2.
    void test_representative(const Row &r) const {
        for(unsigned d=1;d<all;++d) {
            int q=0;
            for(W w:r) if(w) {
                int a=length(w&mask[d]);
                q+=std::min(a,length(w)-a);
            }
            check(q>=minimum[d],"representative fails a switch or cut test");
        }
    }
    // For the independent count fix a family of switched words first.
    // The resulting incidence totals z suffice. Try all 1024 choices
    // on D, skipping the two trivial switches.
    bool obstructed(W z) const {
        W occupied=slots(z);
        for(unsigned d=0;d<=all;++d) {
            if((!d && !z) || (d==all && z==capacity)) continue;
            if(std::popcount(occupied^mask[d])<minimum[d]) return true;
        }
        return false;
    }
};

struct Tally {
    Count rows=0,roots=0;
    void add(int bits, Count weight=1) {
        check(bits>=0 && bits<=8,"out of range parity dimension");
        rows+=weight; roots+=weight*(Count{1}<<bits);
    }
    bool operator==(const Tally &) const =default;
};

struct ReadRows {
    const Family &family;
    vector<Perm> stabilizer;
    std::set<Row> seen;
    Tally representatives,labeled;
    explicit ReadRows(const Family &f, const vector<Perm> &perms):family(f) {
        for(const auto &p:perms)
            if(transform(f.e,p)==f.e) stabilizer.push_back(p);
        check(!stabilizer.empty(),"empty stabilizer");
    }
    void accept(const vector<string> &words) {
        check(!words.empty() && words.size()<=8,"wrong word count");
        Row r{};
        W remaining=family.capacity;
        int bits=0,n=0;
        for(const auto &s:words) {
            W w=0;
            for(char c:s) {
                check('0'<=c && c<='9',"invalid label");
                int v=c-'0';
                check(digit(remaining,v)>0,"too many incidences");
                remaining-=unit(v); w+=unit(v);
            }
            check(allowed_word(w),"word violates arithmetic, size or triple test");
            check(family.permitted_two(w),"suppressible two-terminal piece");
            bits+=free_bit(w); r[n++]=w;
        }
        check(remaining==0,"missing incidences");
        family.test_representative(r);
        std::sort(r.begin(),r.end());
        Row canonical=r;
        unsigned automorphisms=0;
        for(const auto &p:stabilizer) {
            Row image=transform(r,p);
            if(image==r) ++automorphisms;
            canonical=std::min(canonical,image);
        }
        check(automorphisms && stabilizer.size()%automorphisms==0,
              "incorrect row stabilizer");
        check(seen.insert(canonical).second,"input repeats an orbit");
        representatives.add(bits);
        labeled.add(bits,stabilizer.size()/automorphisms);
    }
};

// Enumerate words by selecting a subinventory of what is left.
// No shape list or partition of side totals is used.
struct Counter {
    const Family &family;
    vector<unsigned char> bad,valid,forbidden,free,ready;
    vector<vector<W>> cache;
    Count raw=0,two_ok=0;
    Tally count;
    explicit Counter(const Family &f):family(f),bad(limit),valid(limit),
            forbidden(limit),free(limit),ready(limit),cache(limit) {
        auto visit=[&](auto &&self,int i,W w)->void {
            if(i==10) {
                bad[w]=family.obstructed(w);
                valid[w]=allowed_word(w);
                forbidden[w]=!family.permitted_two(w);
                free[w]=free_bit(w);
                return;
            }
            for(W k=0;k<=digit(family.capacity,i);++k)
                self(self,i+1,w+k*unit(i));
        };
        visit(visit,0,0);
        check(!bad[0] && !bad[family.capacity],"failed constant family");
    }
    const vector<W> &choices(W rem) {
        auto &v=cache[rem];
        if(ready[rem]) return v;
        ready[rem]=1;
        int bound=length(rem)/2;
        auto visit=[&](auto &&self,int i,int t,W w)->void {
            if(i==10) {
                if(valid[w]) v.push_back(order(w));
                return;
            }
            int cap=std::min(int(digit(rem,i)),bound-t);
            for(int k=0;k<=cap;++k) self(self,i+1,t+k,w+W(k)*unit(i));
        };
        visit(visit,0,0,0);
        std::sort(v.begin(),v.end());
        return v;
    }
    // Prefix words have nondecreasing (length,base-four word) keys.
    // The array stores all sums of subfamilies of the current prefix.
    // At acceptance the last word is omitted by complementation.
    std::array<W,128> sums{};
    void enumerate(W rem, W lower, int depth, int bits, bool allowed, bool good) {
        check(depth>=0 && depth<=7,"word bound exceeded");
        if(valid[rem] && order(rem)>=lower) {
            ++raw;
            if(allowed && !forbidden[rem]) {
                ++two_ok;
                if(good) count.add(bits+free[rem]);
            }
        }
        if(length(rem)<2*int(lower/limit)) return;
        const auto &v=choices(rem);
        for(auto it=std::lower_bound(v.begin(),v.end(),lower);it!=v.end();++it) {
            check(depth<7,"too many remaining words");
            W w=(*it)%limit;
            bool keep=allowed && !forbidden[w];
            bool pass=good && keep;
            if(pass) {
                unsigned n=1u<<depth;
                for(unsigned j=0;j<n;++j) {
                    W z=sums[j]+w;
                    sums[n+j]=z;
                    if(bad[z]) { pass=false; break; }
                }
            }
            enumerate(rem-w,*it,depth+1,bits+free[w],keep,pass);
        }
    }
    void run() { enumerate(family.capacity,2u*limit,0,0,true,true); }
};
}

int main(int argc,char **argv) try {
    check(argc==2,"usage: check_layouts layouts.txt");
    std::ifstream in(argv[1]);
    check(in.good(),"cannot read layout file");
    const auto perms=group();
    const auto types=crossings(perms);
    std::map<string,vector<vector<string>>> rows;
    string line;
    while(std::getline(in,line)) {
        std::istringstream stream(line);
        string e,s;
        if(!(stream>>e)) continue;
        check(types.contains(e),"wrong crossing representative");
        vector<string> words;
        while(stream>>s) words.push_back(s);
        rows[e].push_back(words);
    }
    check(in.eof(),"layout read error");
    std::cout<<"E stab raw after_two labeled labeled_roots orbits roots\n";
    Count orbits=0,roots=0;
    for(const auto &[e,edges]:types) {
        Family family(edges);
        ReadRows list(family,perms);
        for(const auto &words:rows[e]) list.accept(words);
        Counter fresh(family);
        fresh.run();
        check(list.labeled==fresh.count,"orbit expansion differs from independent count");
        std::cout<<e<<' '<<list.stabilizer.size()<<' '<<fresh.raw<<' '<<fresh.two_ok<<' '
            <<fresh.count.rows<<' '<<fresh.count.roots<<' '<<list.representatives.rows
            <<' '<<list.representatives.roots<<std::endl;
        orbits+=list.representatives.rows;
        roots+=list.representatives.roots;
    }
    check(orbits==15398 && roots==189770,"unexpected representative or parity count");
    std::cout<<"Verified "<<orbits<<" layout orbits and "<<roots<<" root masks.\n";
    return 0;
} catch(const std::exception &error) {
    std::cerr<<"ERROR: "<<error.what()<<'\n';
    return 1;
}
