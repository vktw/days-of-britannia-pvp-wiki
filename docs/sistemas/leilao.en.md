---
description: "Global auction with .auction: duration, bids, commission, and bank items."
---

# Auction

The global **auction** trades items between players with the **.auction**
command: list any tradeable item from your backpack for **24**, **48**, or
**72** hours, at the starting price and increment you choose (up to **10**
auctions per account).

A bid comes from your bank gold and returns if outbid; a bid in the last
**5 minutes** extends the auction by **5 minutes**. No one sees who sells or
who bids. After the first bid the auction cannot be cancelled; a sale pays
the price less a **10%** commission, and an unsold item returns to your bank.

In the window, each lot's picture, name, bid, time left, and button line up on
the same row. You can also auction items from your bank: with the bank open,
use the command and pick the item straight from it, even from inside a bag.
Filled commodity deeds go up too: the deed auctions with the goods inside
(empty is refused). The window is wider so bids up to **100,000,000** fit.
The server's weekly lots are [further down](#the-servers-weekly-auctions).

Auctions have their own Discord channel: each auction is announced when it
opens, again at most once an hour when it gets new bids, and when it ends. No
announcement shows who sells or bids.

## The server's weekly auctions

The server also lists lots in `.auction`. Since 3.5.0 they are these, all open for
**48 hours** and rising in steps of **1,000**:

| Lot | When (Brasília) | Starting bid |
|---|---|---:|
| Bloodfrost mount | Monday to Wednesday, at 20:00 | 100,000 |
| Exclusive clothing dye | Wednesday to Friday, at 20:00 | 50,000 |
| Weapon of Power | Every week | 20,000 |
| Shield of Fortification | Every week | 20,000 |
| Weapon of Vanquishing | Every week | 100,000 |
| Shield of Invulnerability | Every week | 100,000 |

- **Bloodfrost** is a colour found only in the auction. Four horses, a llama and three ostards take turns. The mount comes in a statuette, does not breed and may be sold on.
- **The dyes** have one use and are also found only in the auction. The colours take turns: **Sunset**, **Moonlight**, **Scarletwood** and **Frostberry**.

<figure class="dob-figure"><img src="/assets/wiki/leilao/bloodfrost.webp?v=20261229" alt="Eight mounts in blood red and frost white, among horses, a llama and ostards" width="960" height="535" loading="lazy"><figcaption>The Bloodfrost mounts.</figcaption></figure>

<figure class="dob-figure"><img src="/assets/wiki/leilao/tintas.webp?v=20261229" alt="Robes and dresses in the four auction dyes: Sunset, Moonlight, Scarletwood and Frostberry" width="960" height="607" loading="lazy"><figcaption>The four dyes on a robe and on a dress.</figcaption></figure>

## Keep exploring

See [Commands](../comandos.md) for `.auction` and [Kharag](kharag.md) for the
craft orders that end up auctioned.

!!! success "Status: 3.5.0"
    Global player-to-player item auction.
