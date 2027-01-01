# Designing with AI · Lessons learned

Advice for designing something with an AI as your assistant, whatever you are designing. It comes from months of building
this robot with Claude. Each lesson is general, and the line under it shows where the Spider-Bot taught it.

> **In short.** Know what the result must be like before asking how it works. Set limits before you start. Keep every
> attempt fast and easy to look at. Have someone who did not make the change judge it. Write everything down, and trust
> nothing until it has been tested.

**Contents:** [Before you start](#before-you-start) · [While you design](#while-you-design) ·
[Before you believe it](#before-you-believe-it) · [To keep the project healthy](#to-keep-the-project-healthy)

## Before you start

### 1. Start from the result, not from how it works

An AI is good at solving the technical problem in front of it, and it will happily solve it while the design drifts away
from what you wanted. Decide first what the result must look like or feel like to use. Then make the inside fit.

*In the Spider-Bot:* the first design started from the mechanism. It worked on screen but no longer looked like the toy,
and it was [dropped after nine days](build-log/4-looks-first.md#redesign-looks-first).

<table>
<tr>
<td width="50%"><img src="build-log/images/first-design-side.png" width="400" alt="The first design from the side: a dome on a tall black base with thin straight legs"></td>
<td width="50%"><img src="build-log/images/mark-1-eyes.jpg" width="400" alt="The finished robot on a foam mat, eyes lit"></td>
</tr>
<tr>
<td><em>Fig. 1a · Starting from the mechanism.</em></td>
<td><em>Fig. 1b · Starting from the looks.</em></td>
</tr>
</table>

### 2. Give it a reference

«Make it look good» cannot be checked. «Make it look like this» can. The reference may be a photo or a 3D model, but also
a drawing, a list of requirements, a table of measurements or a product you like. Say how close is close enough, and what
may be different.

*In the Spider-Bot:* the reference was [a fan's model of the toy](build-log/2-carcass.md#carcass-base-model), and «more or
less like it» was enough.

### 3. Think from the top down

Left alone, an AI goes straight to the details. Settle the big decisions first: size, then layout, then how it moves or
works, and the details last. Do not let it polish one level while the level above is still open.

*In the Spider-Bot:* fixing thin parts one by one led nowhere. Choosing
[the robot's size first](build-log/4-looks-first.md#top-down-redesign-phase-1-size-s-10) solved most of them at once.

### 4. Set rules and limits

An AI does not get tired and does not know when to stop. Agree the rules before the work starts:

- **Time:** how long a task, or one run of the model, may take.
- **Tokens:** how much a task may spend before it stops and reports back.
- **Attempts:** after two failed tries, stop and question the approach instead of trying a third.
- **Decisions:** what it may decide alone, and what it must ask you.

*In the Spider-Bot:* two agents spent [about 270,000 tokens](https://github.com/Morante-robotics/spider-bot-replica/blob/0900d34/ai-log.md)
without giving a single number, and had to be stopped by hand.

## While you design

### 5. Keep every attempt fast

The faster you can see a change, the more ideas you can try. Begin with simple shapes or a rough draft, and add detail
only to what is already approved. If a model takes minutes to load, simplify it before going on. Something simpler that
looks the same is usually better.

*In the Spider-Bot:* any step over 40 seconds was treated as a fault. Simpler shapes cut one part
[from 28 minutes to 22 seconds](build-log/4-looks-first.md#fast-shells-clearances-designed-not-computed).

### 6. Make it easy to change

You will change your mind, so ask for a design driven by parameters: change one number and everything that depends on it
follows. It also lets the AI work on the design as text, which it can read, compare and correct.

*In the Spider-Bot:* the downloaded 3D files could not be edited, so every part was
[rebuilt from parameters](build-log/4-looks-first.md#meshes-become-parameters). Later the whole robot could change size.

### 7. Ask for pictures, and look at them

A list of numbers or «done, everything passes» does not show whether the result is right. Ask for an image with every
change: the reference, before and after, always from the same views. Mistakes that no check looks for are often obvious
to the eye.

*In the Spider-Bot:* sheets like Fig. 2 made it possible to approve a change in a moment.

<img src="build-log/images/speed-1-windows.png" alt="One part from four sides and a close-up, in three columns: the reference, before and after" width="480">

*Fig. 2 · One part in three columns: the reference, before and after (labels in Spanish).*

### 8. Use an independent judge

Whoever makes a change tends to find it good, and an AI is no exception. Have a separate agent compare each version with
the reference. It should not know how the change was made or why: it gets only the reference, the result and the
criteria, and returns a score and what to improve. What it compares depends on your reference: images, requirements,
measurements or the tone of a text. The judge filters, and the last word is still yours.

*In the Spider-Bot:* a judge that saw only pictures scored how much the robot looked like the model. It had to reach 0.6
out of 1, and [it got 0.66](build-log/4-looks-first.md#n2-round-r00-the-inside-and-the-leg-hold) before the final yes.

### 9. Divide the work between agents

One long conversation that does everything gets slow, expensive and confused. Give each agent one task, only the files it
needs, and a clear way to know it has finished. Keep designing, fixing, reviewing and documenting apart.

*In the Spider-Bot:* a separate review before printing found
[two faults that every automatic check had missed](build-log/4-looks-first.md#pre-print-review-spine-stubs-a-dropped-snap-and-the-kit).

## Before you believe it

### 10. Question everything

An AI sounds just as sure when it is wrong. Ask how it knows: was it measured, calculated or assumed? Ask for the
options it rejected and why. Question your own ideas too, because it will often agree with you.

*In the Spider-Bot:* the log said which way the motor had to turn. It had only been reasoned, never tested, and it was
[the wrong way](build-log/5-final-assembly.md#process-lessons-from-a-physics-verified-robot).

### 11. Turn every mistake into a check

Telling an AI «be careful with this» does not last. When something fails, add an automatic check that would have caught
it, and make sure it fails on the old version. Remember that passing only means that what you thought of checking is
right.

*In the Spider-Bot:* the first full body passed every check and
[still rocked on its base](build-log/5-final-assembly.md#robot-batch-1b-body-and-legs-on-the-base). The check
counted a part as held if it only touched another.

### 12. Test in the real world, early and small

The AI has never held what you are making. It does not know how your machine, your materials or your users behave, what
the shops sell or where a finger fits. Test the riskiest part first, as a small and cheap trial, and give it the results.

*In the Spider-Bot:* the small test prints were skipped once, and
[the robot could not be assembled](build-log/4-looks-first.md#batch-1-result-the-mechanism-is-not-printable-at-this-size).

## To keep the project healthy

### 13. Document every step

A new session starts from zero: what is not written in the project is lost. Write down each decision, its reason and what
was tried, the same day. It is the AI's memory, and also yours.

*In the Spider-Bot:* one decision existed [only in a chat](https://github.com/Morante-robotics/spider-bot-replica/commit/5a22f72)
that was cut off by the usage limit. It was written down two days late.

### 14. Go back over your decisions

A decision is right for what you knew that day. Review the important ones at the end of each phase and whenever
something fails, including the ideas you rejected.

*In the Spider-Bot:* an idea for the gears [set aside in November](build-log/4-looks-first.md#top-down-redesign-phase-3-simplify-and-the-leg-joint)
was part of [the solution in December](build-log/5-final-assembly.md#the-jam-the-new-drive-train-and-the-whole-robot-closed).

### 15. Clean up often

AI produces a lot: files, versions, notes, code. All of it costs time and tokens when it is read again, and old
information leads to new mistakes. At the end of each phase, have an agent look for what is not needed and what is slow.
Choose from its list yourself, and archive instead of deleting.

*In the Spider-Bot:* the build log was cut [from 222 to 86 KB](https://github.com/Morante-robotics/spider-bot-replica/commit/9ea6272)
because the agents were reading all of it.

### 16. Keep your way of working for the next project

Rules, checks, agents and templates are worth as much as the design. Gather them in one place (a harness) that the next
project can start from, and add to it each time you learn something.

*In the Spider-Bot:* they became [robotics-harness](https://github.com/Morante-robotics/robotics-harness), where the next
robot will start.

[↑ Back to the robot](README.md)
