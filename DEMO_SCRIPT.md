# Demo script: Chips Sales and Store Trial

Video: [DEMO_VIDEO.mp4](./DEMO_VIDEO.mp4) (48 s, Real Output)

| Time | On screen | Narration |
|---|---|---|
| 0:00-0:09 | Title card | A shop changes its layout, and sales go up. Was it the layout, or just a good month? This Quantium job simulation answers that. |
| 0:09-0:18 | Architecture diagram | For each trial store, the analysis finds a similar store that did not change. The difference between them shows the effect of the trial. |
| 0:18-0:27 | The comparison, run today | All three trial stores sold more than their control stores. The match for store eighty eight is weaker, so that result is less certain. |
| 0:27-0:37 | Trial and control stores | The grey area is the trial. The orange line is the trial store, and the blue line is the similar store, scaled to the same size. |
| 0:37-0:47 | How to run and status | The original notebook picked its control stores by similarity of trend only, so its pairs are different. The notebook and the slides are in the folder. |

<!-- detailed-video:start -->
## Detailed video

Video: [DEMO_VIDEO_DETAILED.mp4](./DEMO_VIDEO_DETAILED.mp4) (3:14, 1080p)

| Time | On screen | Narration |
|---|---|---|
| 0:00 | The effect was there before the trial | My test said that a new shop layout changed sales. Then I ran it on the months before, and it found a difference there, too. |
| 0:08 | Did the new layout sell more? | A supermarket tests a new layout for chips in three stores. Sales go up. |
| 0:14 | Did the new layout sell more? | But maybe they would have gone up anyway. To know that, you need a store that changed nothing. |
| 0:21 | What it can do | These are the main features. 264,834 purchase records. Control store for each trial store. |
| 0:31 | What it can do | Also: before and after comparison. Final presentation. |
| 0:36 | Architecture | More than two hundred sixty thousand purchases become monthly sales. |
| 0:41 | Architecture | For each trial store, the code looks for a similar store. That is the control store. |
| 0:47 | Architecture | Then it compares the two, and writes the report. |
| 0:51 | One run, step by step | Here is one run, step by step. Add up sales for each store and month. Find the most similar store before the trial. |
| 1:00 | One run, step by step | Then: scale the control store. Compare sales during the trial. |
| 1:06 | How the code is organised | The code has 4 main parts: trial notebook, data, rerun and slides. |
| 1:12 | How the code is organised | The best place to start reading is the first one. Its job: original analysis. |
| 1:19 | Finding a similar store | Similar means two things: about the same size, and the same ups and downs. |
| 1:24 | Finding a similar store | The best mix of both wins. Then the control is scaled to the same size. |
| 1:31 | The comparison | Store seventy seven sold twenty six percent more than its control. |
| 1:35 | The comparison | For store eighty eight, the match is weak, so be careful with that number. |
| 1:40 | Three pictures | The grey area is the trial. The orange line should be above the blue one, but only there. |
| 1:47 | Three pictures | In store seventy seven, the lines cross often before the trial, too. So part of the difference is only noise. |
| 1:55 | The test in the notebook | The original notebook looks only at the ups and downs, not at the size. |
| 2:00 | The test in the notebook | Then a statistical test compares the sales of the two stores directly. |
| 2:05 | What the test really found | It reports a clear effect for store seventy seven. But its control store is four times as large. |
| 2:12 | What the test really found | And the same test finds a difference before the trial, too. So it measures the size, not the layout. |
| 2:19 | In one sentence | Without a fair control, every growth looks like a success. |
| 2:24 | Design choices | Why is it built this way? Control stores separate the layout effect from the season. |
| 2:30 | Size and tools | It is built with Python, pandas, SciPy, Matplotlib and PowerPoint. |
| 2:36 | Size and tools | In total, it has about 207 lines of code in 6 files. There are no automated tests yet. |
| 2:44 | What a reviewer should know | Scale the control store first, and compare the months of the trial only. |
| 2:49 | What a reviewer should know | Three months are few. An honest answer is: probably better, but not proven. |
| 2:55 | What a reviewer should know | This is a simulation for learning, not a job at the company. |
| 3:00 | Run it yourself | To run it yourself, there are two commands. You find them in the README. |
| 3:05 | Run it yourself | Its status today: completed, comparison rerun. |
| 3:10 | Closing card | A good comparison starts with a fair partner. |

<!-- detailed-video:end -->
