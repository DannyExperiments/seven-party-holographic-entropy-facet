import CertificateData

namespace V7Prime

set_option maxRecDepth 8192
set_option maxHeartbeats 2000000

abbrev Vector := Nat → Int
abbrev LinearForm := List (Nat × Int)

def dot : LinearForm → Vector → Int
  | [], _ => 0
  | (mask, weight) :: terms, v => weight * v mask + dot terms v

def asVector (coordinates : Array Int) : Vector :=
  fun mask => coordinates.getD mask 0

def q : LinearForm := Data.qTerms.toList

/-- Relabel the mask by swapping B with F and C with G. -/
def permuteMask (mask : Nat) : Nat :=
  (mask &&& 25) ||| ((mask &&& 6) <<< 4) ||| ((mask &&& 96) >>> 4)

def w : LinearForm :=
  q.map (fun (mask, weight) => (permuteMask mask, weight)) ++
    q.map (fun (mask, weight) => (mask, -weight))

def witness : Vector := asVector Data.witness

theorem witness_tight : dot q witness = 0 := by decide

theorem witness_separator : dot w witness = 2808750051872 := by decide

def add (v u : Vector) : Vector := fun mask => v mask + u mask

def scale (a : Int) (v : Vector) : Vector := fun mask => a * v mask

theorem dot_zero (f : LinearForm) : dot f (fun _ => 0) = 0 := by
  induction f with
  | nil => rfl
  | cons term rest ih =>
    rcases term with ⟨mask, weight⟩
    simp [dot, ih]

theorem dot_add (f : LinearForm) (v u : Vector) :
    dot f (add v u) = dot f v + dot f u := by
  induction f with
  | nil => rfl
  | cons term rest ih =>
    rcases term with ⟨mask, weight⟩
    change weight * (v mask + u mask) + dot rest (add v u) =
      weight * v mask + dot rest v + (weight * u mask + dot rest u)
    rw [ih, Int.mul_add]
    omega

theorem dot_scale (f : LinearForm) (a : Int) (v : Vector) :
    dot f (scale a v) = a * dot f v := by
  induction f with
  | nil => simp [dot]
  | cons term rest ih =>
    rcases term with ⟨mask, weight⟩
    change weight * (a * v mask) + dot rest (scale a v) =
      a * (weight * v mask + dot rest v)
    rw [ih, Int.mul_add, Int.mul_left_comm weight a]

def linearCombination : List (Int × Vector) → Vector
  | [] => fun _ => 0
  | (a, v) :: rest => add (scale a v) (linearCombination rest)

/-- A nonzero integer multiple is a finite integer linear combination. -/
def InScaledIntegerSpan (basis : List Vector) (v : Vector) : Prop :=
  ∃ (denominator : Int) (terms : List (Int × Vector)),
    denominator ≠ 0 ∧ (∀ term ∈ terms, term.2 ∈ basis) ∧
      linearCombination terms = scale denominator v

theorem dot_combination_eq_zero
    (f : LinearForm) (basis : List Vector) (terms : List (Int × Vector))
    (annihilates : ∀ v ∈ basis, dot f v = 0)
    (usesBasis : ∀ term ∈ terms, term.2 ∈ basis) :
    dot f (linearCombination terms) = 0 := by
  induction terms with
  | nil => exact dot_zero f
  | cons term rest ih =>
    rcases term with ⟨a, v⟩
    have current := annihilates v (usesBasis (a, v) (List.mem_cons_self ..))
    have remaining := ih (fun t member => usesBasis t (List.mem_cons_of_mem _ member))
    simp [linearCombination, dot_add, dot_scale, current, remaining]

theorem not_in_scaled_integer_span
    (f : LinearForm) (basis : List Vector) (v : Vector)
    (annihilates : ∀ u ∈ basis, dot f u = 0)
    (separates : dot f v ≠ 0) :
    ¬ InScaledIntegerSpan basis v := by
  rintro ⟨denominator, terms, nonzero, usesBasis, combination⟩
  have vanishes := dot_combination_eq_zero f basis terms annihilates usesBasis
  rw [combination, dot_scale] at vanishes
  exact (Int.mul_eq_zero.mp vanishes).elim nonzero separates

#print axioms witness_tight
#print axioms witness_separator
#print axioms not_in_scaled_integer_span

end V7Prime
