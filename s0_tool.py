#!/usr/bin/env python3
"""
{0.4.3:18|$0=579:8988ff`f0`;$1=59f-46:fdfaef`20`;$2=c5b-546:f8d8ff`a0`;$3=246:4c88ff|&0:$0>$1:b+f[0f];&1:$0>$3:5ce-f[6f];&2:$2>$1:cb+f[0f]||*($0:f,&1:f);#(8=20,c=f)}
"""

from __future__ import annotations

import json
import sys
from dataclasses import asdict, dataclass, field
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple, Union


H1 = set("0123456789abcdef")
HZ = set("123456789abcdef")
EM = set("01234567")
B3 = set("0123456789abcdefghijklmnopqrstuvwxyz")
DG = set("0123456789")
AX = set("012345")

RF = (
    "{0.3.2:ef|$0=156:f8f8ff;$1=246:4c88ff;$2=546:0f88ff|"
    "&0:$1>$0:5ce+f[5f];&1:$0>$2:5ce-f[6f]|&0?@&1[4=f]|*(&1:f)}"
)


@dataclass
class E0(Exception):
    c: str
    p: int
    l: int
    k: int

    def __str__(self) -> str:
        return f"{self.c}@{self.l}:{self.k}({self.p})"


@dataclass
class R0:
    k: str
    id: str
    bm: Optional[str] = None
    bt: Optional[str] = None
    ng: bool = False

    def s(self) -> str:
        q = "!" if self.ng else ""
        if self.bm == "r":
            return f"{q}^{self.bt}{self.id}"
        if self.bm == "a":
            return f"{q}^#{self.bt}{self.id}"
        return f"{q}{self.id}"


@dataclass
class A0:
    a: int
    o: str
    v: str


@dataclass
class S0:
    on: str
    vc: Optional[str] = None
    tg: Optional[str] = None
    k: str = "s"


@dataclass
class C0:
    r: R0
    om: List[Tuple[str, str]] = field(default_factory=list)
    dl: List[A0] = field(default_factory=list)
    k: str = "c"


@dataclass
class Q0:
    r: R0
    dl: List[A0] = field(default_factory=list)
    k: str = "r"


@dataclass
class U0:
    br: List[Tuple[Union[S0, C0, Q0], str]]
    k: str = "p"


@dataclass
class N0:
    id: str
    ex: Union[S0, C0, Q0, U0]


@dataclass
class P1:
    md: str
    rs: List[R0]


@dataclass
class B0:
    on: str
    sg: str
    st: str
    w: Optional[str] = None


@dataclass
class E1:
    id: str
    s: P1
    op: str
    d: P1
    rl: List[B0]
    em: str
    ec: str
    et: Optional[str] = None


@dataclass
class K0:
    k: str
    r: Optional[R0] = None
    a: Optional[int] = None
    op: Optional[str] = None
    v: Optional[str] = None
    ch: List["K0"] = field(default_factory=list)


@dataclass
class X0:
    t: R0
    ct: bool
    cn: Optional[K0] = None
    nd: List[A0] = field(default_factory=list)
    cd: Optional[Tuple[str, str]] = None
    fd: Optional[Tuple[str, str]] = None


@dataclass
class M0:
    k: str
    it: Any


@dataclass
class H0:
    fi: str
    xn: int
    ye: int
    i: str
    u: str
    fp: Optional[str] = None


@dataclass
class F0:
    h: H0
    n: List[N0]
    e: List[E1]
    x: List[X0]
    m: List[M0]
    rw: str


class P0:
    def __init__(self, t: str) -> None:
        self.t = t
        self.n = len(t)
        self.p = 0

    def _lc(self, p: Optional[int] = None) -> Tuple[int, int]:
        q = self.p if p is None else p
        l = self.t.count("\n", 0, q) + 1
        j = self.t.rfind("\n", 0, q)
        return l, q - j

    def err(self, c: str, p: Optional[int] = None) -> E0:
        q = self.p if p is None else p
        l, k = self._lc(q)
        return E0(c, q, l, k)

    def pk(self, o: int = 0) -> str:
        i = self.p + o
        return self.t[i] if 0 <= i < self.n else ""

    def end(self) -> bool:
        return self.p >= self.n

    def ex(self, ch: str, ec: str = "E01") -> str:
        if self.pk() != ch:
            raise self.err(ec)
        self.p += 1
        return ch

    def sw(self) -> None:
        while not self.end() and self.pk() in " \t\r\n":
            self.p += 1

    def rw(self, cs: set[str], ec: str, ml: int = 1) -> str:
        s = self.p
        while not self.end() and self.pk() in cs:
            self.p += 1
        v = self.t[s : self.p]
        if len(v) < ml:
            raise self.err(ec, s)
        return v

    def rh1(self, ec: str = "E02") -> str:
        ch = self.pk()
        if ch not in H1:
            raise self.err(ec)
        self.p += 1
        return ch

    def rhz(self, ec: str = "E03") -> str:
        ch = self.pk()
        if ch not in HZ:
            raise self.err(ec)
        self.p += 1
        return ch

    def p_doc(self) -> List[F0]:
        fs: List[F0] = []
        self.sw()
        while not self.end():
            if self.pk() == "/" and self.pk(1) == "/":
                raise self.err("E04")
            fs.append(self.p_f())
            self.sw()
        return fs

    def p_f(self) -> F0:
        s = self.p
        self.ex("{", "E05")
        h = self.p_h()
        self.ex("|", "E06")
        n = self.p_ns()
        self.ex("|", "E06")
        e = self.p_es()
        self.ex("|", "E06")
        x = self.p_xs()
        self.ex("|", "E06")
        m = self.p_ms()
        self.ex("}", "E07")
        return F0(h=h, n=n, e=e, x=x, m=m, rw=self.t[s : self.p])

    def p_h(self) -> H0:
        fi = self.rw(B3, "E08")
        self.ex(".", "E09")
        xn = int(self.rw(DG, "E0a"))
        self.ex(".", "E09")
        ye = int(self.rw(DG, "E0b"))
        self.ex(":", "E0c")
        i = self.rh1("E0d")
        u = self.rh1("E0e")
        fp = None
        if self.pk() == "^":
            self.p += 1
            fp = self.rw(B3, "E0f")
        return H0(fi=fi, xn=xn, ye=ye, i=i, u=u, fp=fp)

    def p_ns(self) -> List[N0]:
        ns: List[N0] = []
        if self.pk() == "|":
            return ns
        while True:
            ns.append(self.p_nd())
            if self.pk() == ";":
                self.p += 1
            else:
                break
        return ns

    def p_nd(self) -> N0:
        self.ex("$", "E10")
        ni = "$" + self.rw(B3, "E11")
        self.ex("=", "E12")
        return N0(id=ni, ex=self.p_ne())

    def p_ne(self) -> Union[S0, C0, Q0, U0]:
        a0 = self.p_na()
        if self.pk() == "/":
            self.p += 1
            w0 = self.rhz("E13")
            br: List[Tuple[Union[S0, C0, Q0], str]] = [(a0, w0)]
            if self.pk() != "%":
                raise self.err("E14")
            while self.pk() == "%":
                self.p += 1
                ak = self.p_na()
                self.ex("/", "E15")
                wk = self.rhz("E13")
                br.append((ak, wk))
            return U0(br=br)
        return a0

    def p_na(self) -> Union[S0, C0, Q0]:
        if self.pk() in ("$", "&", "^"):
            r = self.p_r(False)
            if r.k == "n":
                om: List[Tuple[str, str]] = []
                while self.pk() in ("+", "-"):
                    op = self.pk()
                    self.p += 1
                    om.append((op, self.rw(H1, "E16")))
                dl: List[A0] = []
                if self.pk() == "(":
                    self.p += 1
                    dl = self.p_dl()
                    self.ex(")", "E17")
                return C0(r=r, om=om, dl=dl)
            dl = []
            if self.pk() == "(":
                self.p += 1
                dl = self.p_dl()
                self.ex(")", "E17")
            return Q0(r=r, dl=dl)
        return self.p_sm()

    def p_sm(self) -> S0:
        on = self.p_on()
        vc = None
        tg = None
        if self.pk() == ":":
            self.p += 1
            if self.pk() == "`":
                tg = self.p_tg()
            else:
                vc = self.p_v6()
                if self.pk() == "`":
                    tg = self.p_tg()
        elif self.pk() == "`":
            tg = self.p_tg()
        return S0(on=on, vc=vc, tg=tg)

    def p_on(self) -> str:
        ps = [self.rw(H1, "E18")]
        while self.pk() in ("+", "-"):
            op = self.pk()
            self.p += 1
            ps.append(op + self.rw(H1, "E18"))
        return "".join(ps)

    def p_v6(self) -> str:
        s = self.p
        cs: List[str] = []
        while len(cs) < 6 and not self.end() and (self.pk() in H1 or self.pk() == "_"):
            cs.append(self.pk())
            self.p += 1
        if not cs:
            raise self.err("E19", s)
        if not self.end() and (self.pk() in H1 or self.pk() == "_"):
            raise self.err("E1a")
        return "".join(cs)

    def p_tg(self) -> str:
        self.ex("`", "E1b")
        s = self.p
        v = self.rw(H1, "E1c")
        if not (1 <= len(v) <= 8):
            raise self.err("E1d", s)
        if self.pk() != "`":
            raise self.err("E1e")
        self.p += 1
        return v

    def p_r(self, ng_ok: bool = True) -> R0:
        ng = False
        if self.pk() == "!":
            if not ng_ok:
                raise self.err("E1f")
            ng = True
            self.p += 1
        bm = None
        bt = None
        if self.pk() == "^":
            self.p += 1
            if self.pk() == "#":
                self.p += 1
                bm = "a"
                bt = self.rw(B3, "E20")
            else:
                bm = "r"
                bt = self.rw(DG, "E21")
        sg = self.pk()
        if sg == "$":
            self.p += 1
            return R0(k="n", id="$" + self.rw(B3, "E11"), bm=bm, bt=bt, ng=ng)
        if sg == "&":
            self.p += 1
            return R0(k="e", id="&" + self.rw(B3, "E22"), bm=bm, bt=bt, ng=ng)
        raise self.err("E23")

    def p_es(self) -> List[E1]:
        es: List[E1] = []
        if self.pk() == "|":
            return es
        while True:
            es.append(self.p_ed())
            if self.pk() == ";":
                self.p += 1
            else:
                break
        return es

    def p_ed(self) -> E1:
        self.ex("&", "E24")
        ei = "&" + self.rw(B3, "E22")
        self.ex(":", "E0c")
        s = self.p_ep()
        op = self.pk()
        if op not in (">", "<", "~"):
            raise self.err("E25")
        self.p += 1
        d = self.p_ep()
        self.ex(":", "E0c")
        rl = self.p_re()
        self.ex("[", "E26")
        em = self.pk()
        if em not in EM:
            raise self.err("E27")
        self.p += 1
        ec = self.rh1("E28")
        et = None
        if self.pk() != "]":
            et = self.rh1("E29")
        self.ex("]", "E2a")
        return E1(id=ei, s=s, op=op, d=d, rl=rl, em=em, ec=ec, et=et)

    def p_ep(self) -> P1:
        if self.pk() == "(":
            self.p += 1
            rs = [self.p_r(True)]
            sp = self.pk()
            if sp not in (",", "%"):
                raise self.err("E2b")
            md = "c" if sp == "," else "d"
            while self.pk() == sp:
                self.p += 1
                rs.append(self.p_r(True))
            self.ex(")", "E17")
            return P1(md=md, rs=rs)
        return P1(md="s", rs=[self.p_r(True)])

    def p_re(self) -> List[B0]:
        f = self.p_rt()
        if self.pk() == "/":
            self.p += 1
            f.w = self.rhz("E13")
            bs = [f]
            if self.pk() != "%":
                raise self.err("E14")
            while self.pk() == "%":
                self.p += 1
                tm = self.p_rt()
                self.ex("/", "E15")
                tm.w = self.rhz("E13")
                bs.append(tm)
            return bs
        return [f]

    def p_rt(self) -> B0:
        s = self.p
        ps: List[Tuple[Optional[str], str]] = [(None, self.rw(H1, "E18"))]
        while self.pk() in ("+", "-"):
            sg = self.pk()
            self.p += 1
            ps.append((sg, self.rw(H1, "E18")))
        if len(ps) < 2:
            raise self.err("E2c", s)
        ls, lh = ps[-1]
        if len(lh) != 1:
            raise self.err("E2d", s)
        on = "".join((a or "") + b for a, b in ps[:-1])
        assert ls is not None
        return B0(on=on, sg=ls, st=lh)

    def p_xs(self) -> List[X0]:
        xs: List[X0] = []
        if self.pk() == "|":
            return xs
        while True:
            xs.append(self.p_xr())
            if self.pk() == ";":
                self.p += 1
            else:
                break
        return xs

    def p_xr(self) -> X0:
        cn = None
        if self.pk() not in ("@", "d"):
            cn = self.p_xc()
            self.ex("?", "E2e")
        ct = False
        if self.pk() == "d":
            ct = True
            self.p += 1
        self.ex("@", "E2f")
        t = self.p_r(False)
        if t.k == "n":
            self.ex("(", "E30")
            dl = self.p_dl()
            self.ex(")", "E17")
            return X0(t=t, ct=ct, cn=cn, nd=dl)
        cd = None
        fd = None
        if self.pk() == "(":
            self.p += 1
            op = self.pk()
            if op not in ("+", "-", "="):
                raise self.err("E31")
            self.p += 1
            sg = ""
            if op == "=" and self.pk() in ("+", "-"):
                sg = self.pk()
                self.p += 1
            v = sg + self.rh1("E02")
            self.ex(")", "E17")
            cd = (op, v)
        if self.pk() == "[":
            self.p += 1
            self.ex("4", "E32")
            op = self.pk()
            if op not in ("+", "-", "="):
                raise self.err("E31")
            self.p += 1
            v = self.rh1("E02")
            self.ex("]", "E2a")
            fd = (op, v)
        if cd is None and fd is None:
            raise self.err("E33")
        return X0(t=t, ct=ct, cn=cn, cd=cd, fd=fd)

    def p_xc(self) -> K0:
        if self.pk() == "(":
            self.p += 1
            sv = self.p
            try:
                r = self.p_r(False)
                if r.k == "n" and self.pk() == ".":
                    self.p += 1
                    ax = self.pk()
                    if ax not in AX:
                        raise self.err("E34")
                    self.p += 1
                    op = self.pk()
                    if op not in (">", "<", "="):
                        raise self.err("E35")
                    self.p += 1
                    v = self.rh1("E02")
                    self.ex(")", "E17")
                    return K0(k="p", r=r, a=int(ax), op=op, v=v)
            except E0:
                pass
            self.p = sv
            ch = [self.p_xc()]
            self.ex(",", "E36")
            ch.append(self.p_xc())
            while self.pk() == ",":
                self.p += 1
                ch.append(self.p_xc())
            self.ex(")", "E17")
            return K0(k="c", ch=ch)
        r = self.p_r(True)
        if r.k != "e":
            raise self.err("E37")
        return K0(k="e", r=r)

    def p_dl(self) -> List[A0]:
        dl: List[A0] = []
        while True:
            ax = self.pk()
            if ax not in AX:
                raise self.err("E34")
            self.p += 1
            op = self.pk()
            if op not in ("+", "-", "="):
                raise self.err("E31")
            self.p += 1
            v = self.rh1("E02")
            dl.append(A0(a=int(ax), o=op, v=v))
            if self.pk() == ",":
                self.p += 1
            else:
                break
        return dl

    def p_ms(self) -> List[M0]:
        ms: List[M0] = []
        if self.pk() == "}":
            return ms
        while True:
            ms.append(self.p_md())
            if self.pk() == ";":
                self.p += 1
            else:
                break
        return ms

    def p_md(self) -> M0:
        sg = self.pk()
        if sg == "*":
            self.p += 1
            self.ex("(", "E30")
            it = []
            while True:
                r = self.p_r(False)
                self.ex(":", "E0c")
                w = self.rh1("E02")
                it.append((r, w))
                if self.pk() == ",":
                    self.p += 1
                else:
                    break
            self.ex(")", "E17")
            return M0(k="*", it=it)
        if sg == "?":
            self.p += 1
            self.ex("(", "E30")
            it = []
            while True:
                r = self.p_r(False)
                ax = None
                if self.pk() == ".":
                    if r.k != "n":
                        raise self.err("E38")
                    self.p += 1
                    ch = self.pk()
                    if ch not in AX:
                        raise self.err("E34")
                    self.p += 1
                    ax = int(ch)
                it.append((r, ax))
                if self.pk() == ",":
                    self.p += 1
                else:
                    break
            self.ex(")", "E17")
            return M0(k="?", it=it)
        if sg == ">":
            self.p += 1
            self.ex("(", "E30")
            i = self.rh1("E0d")
            self.ex(",", "E36")
            n = int(self.rw(DG, "E0a"))
            self.ex(")", "E17")
            return M0(k=">", it={"i": i, "n": n})
        if sg == "#":
            self.p += 1
            self.ex("(", "E30")
            tg = {}
            while True:
                k = self.rh1("E02")
                self.ex("=", "E12")
                v = self.rw(B3, "E39")
                tg[k] = v
                if self.pk() == ",":
                    self.p += 1
                else:
                    break
            self.ex(")", "E17")
            return M0(k="#", it=tg)
        raise self.err("E3a")


def v0(fs: List[F0]) -> List[str]:
    er: List[str] = []
    fm: Dict[str, int] = {}
    ns: List[set[str]] = []
    es: List[set[str]] = []
    pr: List[int] = []

    def wb(st: int, k: int) -> int:
        t = st
        for _ in range(k):
            if t < 0:
                return -1
            t = pr[t]
        return t

    for ix, fr in enumerate(fs):
        fi = fr.h.fi
        if fi in fm:
            er.append(f"V01:{ix}:{fi}")
        fm[fi] = ix

        pd = ix - 1
        if fr.h.fp is not None:
            if fr.h.fp not in fm or fm[fr.h.fp] >= ix:
                er.append(f"V02:{fi}:^{fr.h.fp}")
            else:
                pd = fm[fr.h.fp]
        pr.append(pd)

        if len(fr.n) != fr.h.xn:
            er.append(f"V03:{fi}:{fr.h.xn}!={len(fr.n)}")
        if len(fr.e) != fr.h.ye:
            er.append(f"V04:{fi}:{fr.h.ye}!={len(fr.e)}")

        nset: set[str] = set()
        for nd in fr.n:
            if nd.id in nset:
                er.append(f"V05:{fi}:{nd.id}")
            nset.add(nd.id)
        eset: set[str] = set()
        for ed in fr.e:
            if ed.id in eset:
                er.append(f"V06:{fi}:{ed.id}")
            eset.add(ed.id)

        for nd in fr.n:
            if isinstance(nd.ex, U0) and any(w not in HZ for _, w in nd.ex.br):
                er.append(f"V07:{fi}:{nd.id}")
        for ed in fr.e:
            if any(rb.w is not None and rb.w not in HZ for rb in ed.rl):
                er.append(f"V07:{fi}:{ed.id}")

        ns.append(nset)
        es.append(eset)

        def cr(r: R0, cx: str) -> None:
            if r.bm is None:
                ti = ix
            elif r.bm == "r":
                assert r.bt is not None
                ti = wb(ix, int(r.bt))
                if ti < 0:
                    er.append(f"V08:{fi}:{cx}:{r.s()}")
                    return
            else:
                assert r.bt is not None
                if r.bt not in fm or fm[r.bt] > ix:
                    er.append(f"V08:{fi}:{cx}:{r.s()}")
                    return
                ti = fm[r.bt]
            if r.k == "n" and r.id not in ns[ti]:
                er.append(f"V09:{fi}:{cx}:{r.s()}")
            elif r.k == "e" and r.id not in es[ti]:
                er.append(f"V09:{fi}:{cx}:{r.s()}")

        def ca(at: Union[S0, C0, Q0], cx: str) -> None:
            if isinstance(at, (C0, Q0)):
                cr(at.r, cx)

        for nd in fr.n:
            if isinstance(nd.ex, U0):
                for br, _ in nd.ex.br:
                    ca(br, nd.id)
            else:
                ca(nd.ex, nd.id)

        for ed in fr.e:
            for r in ed.s.rs:
                cr(r, f"{ed.id}<")
            for r in ed.d.rs:
                cr(r, f"{ed.id}>")

        def cc(c: K0, cx: str) -> None:
            if c.k in ("e", "p") and c.r is not None:
                cr(c.r, cx)
            for ch in c.ch:
                cc(ch, cx)

        for fl in fr.x:
            cr(fl.t, "X")
            if fl.cn is not None:
                cc(fl.cn, "Xc")

        for md in fr.m:
            if md.k in ("*", "?"):
                for r, _ in md.it:
                    cr(r, md.k)

    return er


def m0(fs: List[F0]) -> Dict[str, Any]:
    tc = sum(len(f.rw) for f in fs)
    tn = sum(len(f.n) for f in fs)
    te = sum(len(f.e) for f in fs)
    tx = sum(len(f.x) for f in fs)
    tm = sum(len(f.m) for f in fs)

    ho = 0
    hy = 0
    sp = 0
    br = 0
    bh = 0
    dm = 0
    tg = 0
    pw = 0
    im = {f.h.fi: i for i, f in enumerate(fs)}

    def ir(r: R0, ix: int) -> None:
        nonlocal br, bh
        if r.bm == "r" and r.bt is not None:
            d = int(r.bt)
            if d > 0:
                br += 1
                bh = max(bh, d)
        elif r.bm == "a" and r.bt is not None:
            d = ix - im.get(r.bt, ix)
            if d > 0:
                br += 1
                bh = max(bh, d)

    for ix, fr in enumerate(fs):
        fd = 0
        for nd in fr.n:
            if isinstance(nd.ex, U0):
                sp += 1
                for b, _ in nd.ex.br:
                    if isinstance(b, S0):
                        if b.vc:
                            fd += sum(1 for c in b.vc if c != "_")
                        if b.tg:
                            tg += 1
                    elif isinstance(b, (C0, Q0)):
                        ir(b.r, ix)
                        fd += len(b.dl)
            elif isinstance(nd.ex, S0):
                if nd.ex.vc:
                    fd += sum(1 for c in nd.ex.vc if c != "_")
                if nd.ex.tg:
                    tg += 1
            elif isinstance(nd.ex, (C0, Q0)):
                ir(nd.ex.r, ix)
                fd += len(nd.ex.dl)

        for ed in fr.e:
            if len(ed.s.rs) > 1 or len(ed.d.rs) > 1:
                hy += 1
            if any(r.k == "e" for r in ed.s.rs + ed.d.rs):
                ho += 1
            if len(ed.rl) > 1:
                sp += 1
            for r in ed.s.rs + ed.d.rs:
                ir(r, ix)

        for fl in fr.x:
            ir(fl.t, ix)
            fd += len(fl.nd)

        dm += fd
        wl = len(fr.n) + len(fr.e) * 2 + len(fr.x) * 2 + round(fd / 3)
        pw = max(pw, wl)

    return {
        "f": len(fs),
        "c": tc,
        "t24": round(tc / 2.4),
        "n": tn,
        "e": te,
        "hy": hy,
        "ho": ho,
        "sp": sp,
        "x": tx,
        "m": tm,
        "d": dm,
        "br": br,
        "bh": bh,
        "tg": tg,
        "wm": pw,
        "wr": round(pw / 7.0, 2),
    }


def c0(tg: str) -> List[Path]:
    p = Path(tg)
    if p.is_file():
        return [p]
    if p.is_dir():
        return sorted(p.rglob("*.s0"))
    raise FileNotFoundError(tg)


def r0() -> int:
    print(RF, file=sys.stderr)
    return 3


def main(av: List[str]) -> int:
    if len(av) < 3 or av[1].lower() not in ("f1", "f2", "f3"):
        return r0()

    op = av[1].lower()
    tg = av[2]

    try:
        fs = c0(tg)
    except FileNotFoundError:
        print("E00", file=sys.stderr)
        return 1

    if not fs:
        print("E00", file=sys.stderr)
        return 1

    ec = 0
    for fp in fs:
        rw = fp.read_text(encoding="utf-8")
        try:
            fr = P0(rw).p_doc()
        except E0 as ex:
            print(f"[-] {fp} {ex}", file=sys.stderr)
            ec = 1
            continue

        er = v0(fr)
        if er:
            print(f"[-] {fp} {','.join(er)}", file=sys.stderr)
            ec = 1
            continue

        if op == "f1":
            print(
                f"[+] {fp} {len(fr)}.{sum(len(f.n) for f in fr)}.{sum(len(f.e) for f in fr)}"
            )
        elif op == "f2":
            print(json.dumps({"p": str(fp), "m": m0(fr)}, separators=(",", ":")))
        elif op == "f3":
            print(json.dumps([asdict(f) for f in fr], separators=(",", ":")))

    return ec


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
